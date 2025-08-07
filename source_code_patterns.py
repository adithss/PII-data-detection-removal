code_patterns_dictionary ={
        # General programming keywords and constructs
        "General" :[r"\bclass\b", r"\bdef\b", r"\bimport\b", r"\bfrom\b", r"\bfunction\b", 
        r"public\b", r"private\b", r"protected\b", r"\bvoid\b", r"#include\b", 
        r"console\.log\b", r"print\b", r"System\.out\.println\b", r"\bnew\b",
        r"\bvar\b", r"\blet\b", r"\bconst\b", r"if\s*\(", r"else\s*\{",
        r"for\s*\(", r"while\s*\(", r"switch\s*\(", r"case\s*"],
        
        # Java specific
        "Java" :[r'\b(public|private|protected)?\s*(abstract\s+)?\s*class\s+\w+\s*(extends\s+\w+\s*)?(implements\s+\w+\s*)?\s*{',
        r'\b(public|private|protected)?\s*(static\s+)?\s*\w+\s+\w+\s*\(.*?\)\s*{',
        r'\bimport\s+[\w\.]+\s*;',
        r'\bint\b', r'\bfloat\b', r'\bdouble\b', r'\bboolean\b', r'\bchar\b', r'\bnew\b', r'\breturn\b', r'\bvoid\b', 
        r'\bstatic\b', r'\bfinal\b', r'\bthis\b', r'\bextends\b', r'\bimplements\b', r'\bif\s*\(.*?\)\s*{', r'\belse\s*{', 
        r'\bfor\s*\(.*?\)\s*{', r'\bwhile\s*\(.*?\)\s*{', r'\bswitch\s*\(.*?\)\s*{', r'\bcase\s+.*?:', r'System\.out\.println\b'],
        
        # Python specific
        "Python":[r'\bdef\b', r'\bclass\b', r'\bimport\b', r'\bfrom\b', r'\bself\b', r'\bTrue\b', r'\bFalse\b', r'\bNone\b', r'\band\b', r'\bor\b', 
        r'\bif\b', r'\belif\b', r'\belse\b', r'\bfor\b', r'\bin\b', r'\bwhile\b', r'\btry\b', r'\bexcept\b', r'\bprint\b', r'\breturn\b'],
        
        # JavaScript specific
        "Javascript" :[r"\bfunction\b", r"\bconst\b", r"\blet\b", r"\bvar\b", r"\breturn\b", 
        r"\bawait\b", r"\basync\b", r"\bthrow\b", r"\btry\b", r"\bcatch\b"],
        
        # C/C++ specific
        "C":[r"\bvoid\b", r"\bstruct\b", r"\bunion\b", r"\btypedef\b", r"\benum\b", 
        r"\bsizeof\b", r"\bprintf\b", r"\bscanf\b", r"\bmalloc\b", r"\bfree\b"],
        
        # Ruby specific
        "Ruby":[r"\brequire\b", r"\binclude\b", r"\bdef\b", r"\bend\b", r"\bmodule\b",
        r"\bclass\b", r"\bunless\b", r"\buntil\b", r"\bdo\b", r"\bnext\b", r"\bbreak\b"],
        
        # PHP specific
        "PHP":[r"\b<?php\b", r"\bnamespace\b", r"\buse\b", r"\brequire\b", r"\brequire_once\b",
        r"\becho\b", r"\bprint\b", r"\bforeach\b", r"\bwhile\b", r"\btry\b", r"\bcatch\b"],
        
        # Swift specific
        "Swift":[r"\bfunc\b", r"\binit\b", r"\bdeinit\b", r"\bstruct\b", r"\benum\b", 
        r"\bprotocol\b", r"\bextension\b", r"\bguard\b", r"\bdefer\b", r"\bmutating\b",r"\bimport\b", 
        r"\bstruct\b", r"\bfunc\b", r"\bextension\b"],
        
        # TypeScript specific
        "Typescript":[r"\binterface\b", r"\btype\b", r"\bnamespace\b", r"\basync\b", r"\bawait\b",
        r"\bimplements\b", r"\breadonly\b", r"\bstatic\b", r"\bconstructor\b"],
        
        # Go specific
        "Go":[r"\bpackage\b", r"\bfunc\b", r"\bvar\b", r"\bconst\b", r"\bdefer\b",
        r"\bgo\b", r"\bchan\b", r"\binterface\b", r"\bstruct\b", r"\btype\b"],
        
        # Kotlin specific
        "Kotlin":[r"\bfun\b", r"\bval\b", r"\bvar\b", r"\bclass\b", r"\binterface\b", 
        r"\bobject\b", r"\bif\b", r"\belse\b", r"\bwhen\b", r"\bwhile\b",
        r"\bimport\b", r"\bstruct\b", r"\bfunc\b", r"\bextension\b"],
        
        # Rust specific
        "Rust":[r"\bfn\b", r"\bmod\b", r"\bstruct\b", r"\benum\b", r"\bimpl\b",
        r"\buse\b", r"\btrait\b", r"\bunsafe\b", r"\bas\b", r"\blet\b"],
        
        # Perl specific
        "Perl":[r"\bsub\b", r"\bmy\b", r"\buse\b", r"\brequire\b", r"\bpackage\b",
        r"\bif\b", r"\belse\b", r"\belsif\b", r"\bwhile\b", r"\bforeach\b"],
        
        # Shell script specific
        "Shell":[r"\b#!/bin/bash\b", r"\b#!/bin/sh\b", r"\b#!/bin/zsh\b", r"\b#!/bin/csh\b",
        r"\b#!/bin/ksh\b", r"\b#!/bin/dash\b", r"\b#!/usr/bin/env\b", r"\b#!/usr/bin/bash\b"],
        
        # PowerShell specific
        "Powershell":[r"\bfunction\b", r"\bparam\b", r"\bbegin\b", r"\bprocess\b", r"\bend\b",
        r"\bif\b", r"\belse\b", r"\belseif\b", r"\bfor\b", r"\bforeach\b",
        r"\bfunction\b", r"\bparam\b", r"\bbegin\b", r"\bprocess\b", r"\bend\b"],
        
        # SQL specific
        "SQL":[r"\bSELECT\b", r"\bINSERT\b", r"\bUPDATE\b", r"\bDELETE\b", r"\bCREATE\b",
        r"\bALTER\b", r"\bDROP\b", r"\bJOIN\b", r"\bINNER\b", r"\bOUTER\b"],
        
        # XML specific
        "XML":[r"<\bxml\b", r"<\bversion\b", r"<\bencoding\b", r"<\broot\b", r"<\belement\b"],
        
        # YAML specific
        "YAML":[r"\b---\b", r"\bversion\b", r"\bname\b", r"\bvalue\b", r"\barray\b"],
        
        # JSON specific
        "JSON":[r"\{\b\"key\"\b", r"\b:value\b", r"\b\"array\"\b"],
        
        # Bash specific
        "Bash":[r"\#!/bin/bash\b", r"\b#!/bin/sh\b", r"\b#!/bin/zsh\b", r"\b#!/bin/csh\b",
        r"\bif\b", r"\belse\b", r"\belif\b", r"\bwhile\b", r"\bdo\b"],
        
        # R specific
        "R": [
            r"\blibrary\b", r"\brequire\b", r"\bfunction\b", r"\breturn\b"
        ],
        
        # VBScript specific
        "VBScript": [
            r"\bFunction\b", r"\bSub\b", r"\bEnd\b", r"\bIf\b", r"\bThen\b",
            r"\bElse\b", r"\bFor\b", r"\bNext\b", r"\bWhile\b", r"\bDo\b"
        ],
        
        # MATLAB specific
        "MATLAB": [
            r"\bfunction\b", r"\bclassdef\b", r"\bproperties\b", r"\bmethods\b"
        ],
        
        # Fortran specific
        "Fortran": [
            r"\bprogram\b", r"\bend\b", r"\bmodule\b", r"\bfunction\b", r"\bsubroutine\b",
            r"\breal\b", r"\binteger\b", r"\bcharacter\b", r"\blogical\b", r"\bcomplex\b"
        ],
        
        # Scala specific
        "Scala": [
            r"\bdef\b", r"\bval\b", r"\bvar\b", r"\bclass\b", r"\bobject\b"
        ],
        
        # Groovy specific
        "Groovy": [
            r"\bclass\b", r"\bdef\b", r"\bvoid\b", r"\bimport\b", r"\bfrom\b"
        ],
        
        # Clojure specific
        "Clojure": [
            r"\bdefn\b", r"\bdef\b", r"\bns\b", r"\bfn\b", r"\bloop\b"
        ],
        
        # Lisp specific
        "Lisp": [
            r"\bdefun\b", r"\bdefmacro\b", r"\bloop\b", r"\bif\b", r"\bwhen\b"
        ],
        
        # Erlang specific
        "Erlang": [
            r"\b-module\b", r"\bexport\b", r"\bimport\b", r"\bcase\b", r"\bfun\b"
        ],
        
        # Elixir specific
        "Elixir": [
            r"\bdef\b", r"\bdefmodule\b", r"\bdefp\b", r"\bdefstruct\b", r"\bdefdelegate\b"
        ],
        
        # Markdown specific
        "Markdown": [
            r"\b#\b", r"\b##\b", r"\b###\b", r"\b####\b", r"\b#####\b", r"\b######\b",  # Markdown headers
            r"\*\b", r"\*\*\b", r"_\b", r"\b-\b", r"\+\b", r"\b1\.\b", r"\b2\.\b",  # Markdown list markers
            r"\b-\b", r"\b_\b", r"\*\b", r"\*\*\b", r"\b`\b", r"\b~~\b", r"\b\[\b"  # Markdown emphasis
        ],
        
        # Assembly specific
        "Assembly": [
            r"\bsection\b", r"\bglobal\b", r"\bextern\b", r"\bsection\b", r"\bsegment\b",  # Assembly directives
            r"\bEND\b", r"\bENDS\b", r"\bORG\b", r"\bEQU\b", r"\bSEGMENT\b"  # Assembly end directives
        ],
        
        # Prolog specific
        "Prolog": [
            r"\bconsult\b", r"\bpredicate\b", r"\bfact\b", r"\brule\b", r"\bquery\b"
        ],
        
        # VHDL specific
        "VHDL": [
            r"\barchitecture\b", r"\bentity\b", r"\bcomponent\b", r"\bprocess\b", r"\bbegin\b"
        ],
        
        # Verilog specific
        "Verilog": [
            r"\bmodule\b", r"\bendmodule\b", r"\binput\b", r"\boutput\b", r"\bwire\b"
        ],
        
        # Tcl specific
        "Tcl": [
            r"\bproc\b", r"\bnamespace\b", r"\bset\b", r"\bif\b", r"\belse\b"
        ],
        
        # Ada specific
        "Ada": [
            r"\bprocedure\b", r"\bfunction\b", r"\bpackage\b", r"\bend\b", r"\buse\b"
        ],
        
        # Julia specific
        "Julia": [
            r"\bfunction\b", r"\bend\b", r"\bif\b", r"\belseif\b", r"\belse\b"
        ],
        
        # Scheme specific
        "Scheme": [
            r"\bdefine\b", r"\blambda\b", r"\bquote\b", r"\bcond\b", r"\belse\b"
        ],
        
        # Crystal specific
        "Crystal": [
            r"\brequire\b", r"\bdef\b", r"\bend\b", r"\bif\b", r"\belsif\b"
        ],
        
        # Haxe specific
        "Haxe": [
            r"\bclass\b", r"\bfunction\b", r"\bvar\b", r"\bextern\b", r"\binterface\b"
        ],
        
        # ReasonML specific
        "ReasonML": [
            r"\blet\b", r"\btype\b", r"\bexternal\b", r"\bfun\b", r"\bswitch\b"
        ],
        
        # OCaml specific
        "OCaml": [
            r"\blet\b", r"\btype\b", r"\bexternal\b", r"\bfun\b", r"\bmatch\b"
        ],
        
        # F# specific
        "F#": [
            r"\blet\b", r"\btype\b", r"\bmodule\b", r"\bfunction\b", r"\bmatch\b"
        ],
        
        # Dart specific 
        "Dart": [
            r"\bimport\b", r"\bexport\b", r"\bclass\b", r"\bextends\b", r"\bimplements\b"
        ],
        
        # Eiffel specific
        "Eiffel": [
            r"\bclass\b", r"\bfeature\b", r"\binherit\b", r"\bcreate\b", r"\bdo\b"
        ],
        
        # Smalltalk specific
        "Smalltalk": [
            r"\bclass\b", r"\bmethod\b", r"\bself\b", r"\btrue\b", r"\bfalse\b"
        ],
        
        # Elm specific
        "Elm": [
            r"\btype\b", r"\bport\b", r"\bmodule\b", r"\bimport\b", r"\bexposing\b"
        ],
        
        # PureScript specific
        "PureScript": [
            r"\bdata\b", r"\bnewtype\b", r"\bforeign\b", r"\bmodule\b", r"\bimport\b"
        ],
        
        # Racket specific
        "Racket": [
            r"\bdefine\b", r"\bmodule\b", r"\brequire\b", r"\bprovide\b", r"\bmatch\b"
        ],
        
        # Nim specific
        "Nim": [
            r"\bproc\b", r"\bfunc\b", r"\bmethod\b", r"\blet\b", r"\bvar\b"
        ],
        
        # Lua specific
        "Lua": [
            r"\bfunction\b", r"\blocal\b", r"\bend\b", r"\bfor\b", r"\bwhile\b",
            r"\bif\b", r"\bthen\b", r"\belse\b", r"\belseif\b", r"\breturn\b"
        ],
        
        # Erl specific
        "Erl": [
            r"\bmodule\b", r"\bexport\b", r"\bimport\b", r"\bcase\b", r"\bfun\b"
        ],
        
        # Apex specific
        "Apex": [
            r"\bpublic\b", r"\bprivate\b", r"\bprotected\b", r"\bstatic\b", r"\bvoid\b"
        ],
        
        # Solidity specific
        "Solidity": [
            r"\bcontract\b", r"\bfunction\b", r"\bevent\b", r"\bmodifier\b", r"\bview\b"
        ],
        
        # Puppet specific
        "Puppet":[r"\bnode\b", r"\bclass\b", r"\binclude\b", r"\brequire\b", r"\bfile\b"],
        
        # QML specific
        "QML":[r"\bimport\b", r"\bproperty\b", r"\bsignal\b", r"\bComponent\b", r"\bRectangle\b"],
    }

keywords_patterns = [
        # General programming keywords and constructs
        r"\bclass\b", r"\bdef\b", r"\bimport\b", r"\bfrom\b", r"\bfunction\b", 
        r"public\b", r"private\b", r"protected\b", r"\bvoid\b", r"#include\b", 
        r"console\.log\b", r"print\b", r"System\.out\.println\b", r"\bnew\b",
        r"\bvar\b", r"\blet\b", r"\bconst\b", r"if\s*\(", r"else\s*\{",
        r"for\s*\(", r"while\s*\(", r"switch\s*\(", r"case\s*",
        
        # Java specific
        r'\b(public|private|protected)?\s*(abstract\s+)?\s*class\s+\w+\s*(extends\s+\w+\s*)?(implements\s+\w+\s*)?\s*{',
        r'\b(public|private|protected)?\s*(static\s+)?\s*\w+\s+\w+\s*\(.*?\)\s*{',
        r'\bimport\s+[\w\.]+\s*;',
        r'\bint\b', r'\bfloat\b', r'\bdouble\b', r'\bboolean\b', r'\bchar\b', r'\bnew\b', r'\breturn\b', r'\bvoid\b', 
        r'\bstatic\b', r'\bfinal\b', r'\bthis\b', r'\bextends\b', r'\bimplements\b', r'\bif\s*\(.*?\)\s*{', r'\belse\s*{', 
        r'\bfor\s*\(.*?\)\s*{', r'\bwhile\s*\(.*?\)\s*{', r'\bswitch\s*\(.*?\)\s*{', r'\bcase\s+.*?:', r'System\.out\.println\b',
        
        # Python specific
        r'\bdef\b', r'\bclass\b', r'\bimport\b', r'\bfrom\b', r'\bself\b', r'\bTrue\b', r'\bFalse\b', r'\bNone\b', r'\band\b', r'\bor\b', 
        r'\bif\b', r'\belif\b', r'\belse\b', r'\bfor\b', r'\bin\b', r'\bwhile\b', r'\btry\b', r'\bexcept\b', r'\bprint\b', r'\breturn\b',
        
        # JavaScript specific
        r"\bfunction\b", r"\bconst\b", r"\blet\b", r"\bvar\b", r"\breturn\b", 
        r"\bawait\b", r"\basync\b", r"\bthrow\b", r"\btry\b", r"\bcatch\b",
        
        # C/C++ specific
        r"\bvoid\b", r"\bstruct\b", r"\bunion\b", r"\btypedef\b", r"\benum\b", 
        r"\bsizeof\b", r"\bprintf\b", r"\bscanf\b", r"\bmalloc\b", r"\bfree\b",
        
        # Ruby specific
        r"\brequire\b", r"\binclude\b", r"\bdef\b", r"\bend\b", r"\bmodule\b",
        r"\bclass\b", r"\bunless\b", r"\buntil\b", r"\bdo\b", r"\bnext\b", r"\bbreak\b",
        
        # PHP specific
        r"\b<?php\b", r"\bnamespace\b", r"\buse\b", r"\brequire\b", r"\brequire_once\b",
        r"\becho\b", r"\bprint\b", r"\bforeach\b", r"\bwhile\b", r"\btry\b", r"\bcatch\b",
        
        # Swift specific
        r"\bfunc\b", r"\binit\b", r"\bdeinit\b", r"\bstruct\b", r"\benum\b", 
        r"\bprotocol\b", r"\bextension\b", r"\bguard\b", r"\bdefer\b", r"\bmutating\b",r"\bimport\b", 
        r"\bstruct\b", r"\bfunc\b", r"\bextension\b",
        
        # TypeScript specific
        r"\binterface\b", r"\btype\b", r"\bnamespace\b", r"\basync\b", r"\bawait\b",
        r"\bimplements\b", r"\breadonly\b", r"\bstatic\b", r"\bconstructor\b",
        
        # Go specific
        r"\bpackage\b", r"\bfunc\b", r"\bvar\b", r"\bconst\b", r"\bdefer\b",
        r"\bgo\b", r"\bchan\b", r"\binterface\b", r"\bstruct\b", r"\btype\b",
        
        # Kotlin specific
        r"\bfun\b", r"\bval\b", r"\bvar\b", r"\bclass\b", r"\binterface\b", 
        r"\bobject\b", r"\bif\b", r"\belse\b", r"\bwhen\b", r"\bwhile\b",
        r"\bimport\b", r"\bstruct\b", r"\bfunc\b", r"\bextension\b"
        
        # Rust specific
        r"\bfn\b", r"\bmod\b", r"\bstruct\b", r"\benum\b", r"\bimpl\b",
        r"\buse\b", r"\btrait\b", r"\bunsafe\b", r"\bas\b", r"\blet\b",
        
        # Perl specific
        r"\bsub\b", r"\bmy\b", r"\buse\b", r"\brequire\b", r"\bpackage\b",
        r"\bif\b", r"\belse\b", r"\belsif\b", r"\bwhile\b", r"\bforeach\b",
        
        # Shell script specific
        r"\b#!/bin/bash\b", r"\b#!/bin/sh\b", r"\b#!/bin/zsh\b", r"\b#!/bin/csh\b",
        r"\b#!/bin/ksh\b", r"\b#!/bin/dash\b", r"\b#!/usr/bin/env\b", r"\b#!/usr/bin/bash\b",
        
        # PowerShell specific
        r"\bfunction\b", r"\bparam\b", r"\bbegin\b", r"\bprocess\b", r"\bend\b",
        r"\bif\b", r"\belse\b", r"\belseif\b", r"\bfor\b", r"\bforeach\b",
        r"\bfunction\b", r"\bparam\b", r"\bbegin\b", r"\bprocess\b", r"\bend\b",
        
        # SQL specific
        r"\bSELECT\b", r"\bINSERT\b", r"\bUPDATE\b", r"\bDELETE\b", r"\bCREATE\b",
        r"\bALTER\b", r"\bDROP\b", r"\bJOIN\b", r"\bINNER\b", r"\bOUTER\b",
        
        # XML specific
        r"<\bxml\b", r"<\bversion\b", r"<\bencoding\b", r"<\broot\b", r"<\belement\b",
        
        # YAML specific
        r"\b---\b", r"\bversion\b", r"\bname\b", r"\bvalue\b", r"\barray\b",
        
        # JSON specific
        r"\{\b\"key\"\b", r"\b:value\b", r"\b\"array\"\b",
        
        # Bash specific
        r"\#!/bin/bash\b", r"\b#!/bin/sh\b", r"\b#!/bin/zsh\b", r"\b#!/bin/csh\b",
        r"\bif\b", r"\belse\b", r"\belif\b", r"\bwhile\b", r"\bdo\b",
        
        # R specific
        r"\blibrary\b", r"\brequire\b", r"\bfunction\b", r"\breturn\b",
        
        # VBScript specific
        r"\bFunction\b", r"\bSub\b", r"\bEnd\b", r"\bIf\b", r"\bThen\b",
        r"\bElse\b", r"\bFor\b", r"\bNext\b", r"\bWhile\b", r"\bDo\b",
        
        # MATLAB specific
        r"\bfunction\b", r"\bclassdef\b", r"\bproperties\b", r"\bmethods\b",
        
        # Fortran specific
        r"\bprogram\b", r"\bend\b", r"\bmodule\b", r"\bfunction\b", r"\bsubroutine\b",
        r"\breal\b", r"\binteger\b", r"\bcharacter\b", r"\blogical\b", r"\bcomplex\b",
        
        # Scala specific
        r"\bdef\b", r"\bval\b", r"\bvar\b", r"\bclass\b", r"\bobject\b",
        
        # Groovy specific
        r"\bclass\b", r"\bdef\b", r"\bvoid\b", r"\bimport\b", r"\bfrom\b",
        
        # Clojure specific
        r"\bdefn\b", r"\bdef\b", r"\bns\b", r"\bfn\b", r"\bloop\b",
        
        # Lisp specific
        r"\bdefun\b", r"\bdefmacro\b", r"\bloop\b", r"\bif\b", r"\bwhen\b",
        
        # Erlang specific
        r"\b-module\b", r"\bexport\b", r"\bimport\b", r"\bcase\b", r"\bfun\b",
        
        # Elixir specific
        r"\bdef\b", r"\bdefmodule\b", r"\bdefp\b", r"\bdefstruct\b", r"\bdefdelegate\b",
        
        # Markdown specific
        r"\b#\b", r"\b##\b", r"\b###\b", r"\b####\b", r"\b#####\b", r"\b######\b",  # Markdown headers
        r"\*\b", r"\*\*\b", r"_\b", r"\b-\b", r"\+\b", r"\b1\.\b", r"\b2\.\b",  # Markdown list markers
        r"\b-\b", r"\b_\b", r"\*\b", r"\*\*\b", r"\b`\b", r"\b~~\b", r"\b\[\b",  # Markdown emphasis
        
        # Assembly specific
        r"\bsection\b", r"\bglobal\b", r"\bextern\b", r"\bsection\b", r"\bsegment\b",  # Assembly directives
        r"\bEND\b", r"\bENDS\b", r"\bORG\b", r"\bEQU\b", r"\bSEGMENT\b",  # Assembly end directives
        
        # Prolog specific
        r"\bconsult\b", r"\bpredicate\b", r"\bfact\b", r"\brule\b", r"\bquery\b",
        
        # VHDL specific
        r"\barchitecture\b", r"\bentity\b", r"\bcomponent\b", r"\bprocess\b", r"\bbegin\b",
        
        # Verilog specific
        r"\bmodule\b", r"\bendmodule\b", r"\binput\b", r"\boutput\b", r"\bwire\b",
        
        # Tcl specific
        r"\bproc\b", r"\bnamespace\b", r"\bset\b", r"\bif\b", r"\belse\b",
        
        # Ada specific
        r"\bprocedure\b", r"\bfunction\b", r"\bpackage\b", r"\bend\b", r"\buse\b",
        
        # Julia specific
        r"\bfunction\b", r"\bend\b", r"\bif\b", r"\belseif\b", r"\belse\b",
        
        # Scheme specific
        r"\bdefine\b", r"\blambda\b", r"\bquote\b", r"\bcond\b", r"\belse\b",
        
        # Crystal specific
        r"\brequire\b", r"\bdef\b", r"\bend\b", r"\bif\b", r"\belsif\b",
        
        # Haxe specific
        r"\bclass\b", r"\bfunction\b", r"\bvar\b", r"\bextern\b", r"\binterface\b",
        
        # ReasonML specific
        r"\blet\b", r"\btype\b", r"\bexternal\b", r"\bfun\b", r"\bswitch\b",
        
        # OCaml specific
        r"\blet\b", r"\btype\b", r"\bexternal\b", r"\bfun\b", r"\bmatch\b",
        
        # F# specific
        r"\blet\b", r"\btype\b", r"\bmodule\b", r"\bfunction\b", r"\bmatch\b",

        # Dart specific 
        r"\bimport\b", r"\bexport\b", r"\bclass\b", r"\bextends\b", r"\bimplements\b",
        
        # Eiffel specific
        r"\bclass\b", r"\bfeature\b", r"\binherit\b", r"\bcreate\b", r"\bdo\b",
        
        # Smalltalk specific
        r"\bclass\b", r"\bmethod\b", r"\bself\b", r"\btrue\b", r"\bfalse\b",
        
        # Elm specific
        r"\btype\b", r"\bport\b", r"\bmodule\b", r"\bimport\b", r"\bexposing\b",
        
        # PureScript specific
        r"\bdata\b", r"\bnewtype\b", r"\bforeign\b", r"\bmodule\b", r"\bimport\b",
        
        # Racket specific
        r"\bdefine\b", r"\bmodule\b", r"\brequire\b", r"\bprovide\b", r"\bmatch\b",
        
        # Nim specific
        r"\bproc\b", r"\bfunc\b", r"\bmethod\b", r"\blet\b", r"\bvar\b",
        
        # Lua specific
        r"\bfunction\b", r"\blocal\b", r"\bend\b", r"\bfor\b", r"\bwhile\b",
        r"\bif\b", r"\bthen\b", r"\belse\b", r"\belseif\b", r"\breturn\b",
        
        # Erl specific
        r"\bmodule\b", r"\bexport\b", r"\bimport\b", r"\bcase\b", r"\bfun\b",
   
        # Apex specific
        r"\bpublic\b", r"\bprivate\b", r"\bprotected\b", r"\bstatic\b", r"\bvoid\b",
        
        # Solidity specific
        r"\bcontract\b", r"\bfunction\b", r"\bevent\b", r"\bmodifier\b", r"\bview\b",
        
        # Puppet specific
        r"\bnode\b", r"\bclass\b", r"\binclude\b", r"\brequire\b", r"\bfile\b",
        
        # QML specific
        r"\bimport\b", r"\bproperty\b", r"\bsignal\b", r"\bComponent\b", r"\bRectangle\b",
    ]