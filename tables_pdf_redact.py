from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, PageBreak
from reportlab.lib import colors
from reportlab.lib.units import inch
from io import BytesIO
import pandas as pd
from pdf_extract_copy import extract_tables_pdfplumber
from redact import redact


def redact_tables(doc_path):
    tables = extract_tables_pdfplumber(doc_path)
    tables_redacted = []
    if tables:
        for df in tables:
            df_redacted =df.applymap(redact)
            tables_redacted.append(df_redacted)
        tables_pdf = create_pdf_from_dfs(tables_redacted)
        return tables_pdf
    else:
        return None


def split_table(df, max_rows_per_page=40):
    """Splits a DataFrame into multiple tables if it exceeds the max rows per page."""
    tables = []
    for i in range(0, len(df), max_rows_per_page):
        chunk = df.iloc[i:i + max_rows_per_page]
        tables.append(chunk)
    return tables


def fit_table_to_page(table_df,table, page_width=8.5 * inch, padding=0.5 * inch):
    """ Adjusts table column widths to fit within the page bounds. """
    max_chars_per_column = table_df.astype(str).applymap(len).max()
    print(max_chars_per_column)

    font_size = 12
    # Convert the result to a list
    # max_chars_list = max_chars_per_column.tolist()
    total_width = max_chars_per_column.sum()
    total_width *= font_size
    result = [num * 12 for num in max_chars_per_column.tolist()]
    print(total_width,"*",page_width,"*",padding)
    
    if total_width > page_width - padding:
        scale_factor = (page_width - padding) / total_width
        new_col_widths = [w * scale_factor for w in result]
        table._colWidths = new_col_widths

def create_pdf_from_dfs(dataframes):
    # Create a byte stream to hold the PDF
    buffer = BytesIO()
    
    # Create a new PDF document
    pdf = SimpleDocTemplate(buffer, pagesize=letter)
    
    # List to hold elements for the PDF
    elements = []

    for df in dataframes:

        tables = split_table(df)

        for tables_df in tables:
            print(tables_df)

            
            # Convert DataFrame to a list of lists
            data = [tables_df.columns.to_list()] + tables_df.values.tolist()
            
            # Create a Table object
            table = Table(data, repeatRows=1)
            
            # Fit the table to the page width
            fit_table_to_page(tables_df,table)
            
            # Add a table style
            style = TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ])
            table.setStyle(style)
            
            # Add the table to the elements list
            elements.append(table)
            
            # Add a page break after each table except the last one
            elements.append(PageBreak())
    
    # Build the PDF
    pdf.build(elements)
    
    # Get PDF bytes
    pdf_bytes = buffer.getvalue()
    buffer.close()
    
    # Optionally, write to a file
    # with open(output_path, 'wb') as f:
    #     f.write(pdf_bytes)
    
    return pdf_bytes

# Example usage with a list of DataFrames
# dataframes = [pd.DataFrame({'Column 1': [1, 2], 'Column 2': [3, 4]}),
#               pd.DataFrame({'Column A': [5, 6], 'Column B': [7, 8]})]

# # Save and get the PDF
# pdf_bytes = create_pdf_from_dfs(dataframes, 'output.pdf')

if __name__ == "__main__":
    print(inch)
