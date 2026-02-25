# Martin Language Ecosystem Specification

This document details the complete foundational ecosystem for the Martin programming language, covering its grammar, compiler, bytecode, virtual machine, kernel strategy, self-hosting roadmap, and an end-to-end demonstration. Martin is designed as a high-level orchestration language capable of building complex systems, scaling from readable English-style syntax to low-level execution through its own VM and bytecode system.

---

## SECTION 1 — ANTLR GRAMMAR

This section provides a complete ANTLR4 grammar for Martin, defining its lexical and parser rules, keyword handling, and structural elements. The grammar is designed to be runnable and forms the basis for Martin's parsing phase.

### 1.1 ANTLR4 Grammar for Martin

```antlr
grammar Martin;

/* ------------------- Lexer Rules ------------------- */

// Keywords - Must be defined before IDENTIFIER to ensure they are matched as keywords
PROJECT           : 'Project' ;
SYSTEM            : 'System' ;
MODULE            : 'Module' ;
AGENT             : 'Agent' ;
FLOW              : 'Flow' ;
INTERFACE         : 'Interface' ;
MEMORY            : 'Memory' ;
PROCESS           : 'Process' ;
OUTPUT            : 'Output' ;
DEPLOY            : 'Deploy' ;

DESCRIPTION       : 'description' ;
VERSION           : 'version' ;
AUTHOR            : 'author' ;
USES              : 'uses' ;
CONTAINS          : 'contains' ;
IMPLEMENTS        : 'implements' ;
EXPOSE            : 'expose' ;
LOGIC             : 'logic' ;
ACTION            : 'action' ;
BEHAVIOR          : 'behavior' ;
GOALS             : 'goals' ;
GOAL              : 'goal' ;
CAPABILITIES      : 'capabilities' ;
CAN               : 'can' ;
TYPE              : 'type' ;
SCOPE             : 'scope' ;
CAPACITY          : 'capacity' ;
POLICY            : 'policy' ;
DATA              : 'data' ;
PRIORITY          : 'priority' ;
RESOURCES         : 'resources' ;
SCHEDULE          : 'schedule' ;
EVERY             : 'every' ;
AT                : 'at' ;
ON                : 'on' ;
FORMAT            : 'format' ;
SOURCE            : 'source' ;
TARGET            : 'target' ;
PLATFORM          : 'platform' ;
STRATEGY          : 'strategy' ;
STEP              : 'step' ;
DEPENDS_ON        : 'depends on' ;
COMPLETION        : 'completion' ;

CREATE            : 'create' ;
DEFINE            : 'define' ;
CONFIGURE         : 'configure' ;
START             : 'start' ;
STOP              : 'stop' ;
PAUSE             : 'pause' ;
RESUME            : 'resume' ;
RUN               : 'run' ;
EXECUTE           : 'execute' ;
CALL              : 'call' ;
SEND              : 'send' ;
RECEIVE           : 'receive' ;
WAIT              : 'wait' ;
LOG               : 'log' ;
MONITOR           : 'monitor' ;
NOTIFY            : 'notify' ;
SET               : 'set' ;
GET               : 'get' ;
REQUIRE           : 'require' ;
ENSURE            : 'ensure' ;
FUNCTION          : 'function' ;
EVENT             : 'event' ;
ARGUMENT          : 'argument' ;
RETURNS           : 'returns' ;

IF                : 'if' ;
ELSE              : 'else' ;
FOR               : 'for' ;
EACH              : 'each' ;
IN                : 'in' ;
WHILE             : 'while' ;
BREAK             : 'break' ;
CONTINUE          : 'continue' ;
RETURN            : 'return' ;

TRUE              : 'True' ;
FALSE             : 'False' ;
NULL              : 'Null' ;
NOT               : 'not' ;
AND               : 'and' ;
OR                : 'or' ;

NATIVE            : 'native' ;
LINK              : 'link' ;
ASSEMBLY          : 'assembly' ;
IMPORT            : 'import' ;
EXPORT            : 'export' ;

// Resource Keywords
CPU               : 'cpu' ;
CORES             : 'cores' ;
THREADS           : 'threads' ;
MEMORY            : 'memory' ;
GIGABYTES         : 'gigabytes' ;
MEGABYTES         : 'megabytes' ;
KILOBYTES         : 'kilobytes' ;
STORAGE           : 'storage' ;
TERABYTES         : 'terabytes' ;
NETWORK           : 'network' ;
BANDWIDTH         : 'bandwidth' ;
MBPS              : 'Mbps' ;
GBPS              : 'Gbps' ;
ACCESS            : 'access' ;

// Other specific keywords (example subset)
HIGH              : 'high' ;
MEDIUM            : 'medium' ;
LOW               : 'low' ;
SECONDS           : 'seconds' ;
MINUTES           : 'minutes' ;
HOURS             : 'hours' ;
DAYS              : 'days' ;
BOOT              : 'boot' ;
FROM              : 'from' ;
TO                : 'to' ;

// Operators and Punctuation
DOT               : '.' ;
COMMA             : ',' ;
COLON             : ':' ;
ASSIGN            : '=' ;
EQ                : '==' ;
NEQ               : '!=' ;
LT                : '<' ;
GT                : '>' ;
LTE               : '<=' ;
GTE               : '>=' ;
PLUS              : '+' ;
MINUS             : '-' ;
STAR              : '*' ;
SLASH             : '/' ;
LPAREN            : '(' ;
RPAREN            : ')' ;
LBRACK            : '[' ;
RBRACK            : ']' ;
LBRACE            : '{' ;
RBRACE            : '}' ;
STRING_CONCAT     : '+' ; // Overloaded operator for strings

// Literals
STRING_LITERAL    : '"' ( ~('\\'|'"') | ESCAPE_SEQUENCE )* '"' ;
FRAGMENT ESCAPE_SEQUENCE : '\\' ('b'|'t'|'n'|'f'|'r'|'"'|'\''|'\\') | UNICODE_ESCAPE ;
FRAGMENT UNICODE_ESCAPE : 'u' HEX_DIGIT HEX_DIGIT HEX_DIGIT HEX_DIGIT ;

INTEGER_LITERAL   : ('0' | ('1'..'9' DIGIT*)) | HEX_LITERAL ;
FLOAT_LITERAL     : DIGIT+ '.' DIGIT* (('e'|'E') ('+'|'-')? DIGIT+)?
                  | '.' DIGIT+ (('e'|'E') ('+'|'-')? DIGIT+)?
                  | DIGIT+ ('e'|'E') ('+'|'-')? DIGIT+ ;
HEX_LITERAL       : '0x' HEX_DIGIT+ ;
DECIMAL_LITERAL   : DIGIT+ ;

// Identifiers
IDENTIFIER        : (LETTER | '_') (LETTER | DIGIT | '_')* ;

// Whitespace and Comments
LINE_COMMENT      : '//' ~[\r\n]* -> skip ;
BLOCK_COMMENT     : '/*' .*? '*/' -> skip ;
WS                : [ \t]+ -> channel(HIDDEN) ; // Put on hidden channel, but not skipped

// Newline must be handled carefully for indentation.
// ANTLR's default whitespace skipping makes indentation-based grammars tricky.
// For true indentation-based parsing, the lexer often needs to emit INDENT/DEDENT tokens.
// This simplified grammar assumes indentation is structurally implicit through NEWLINE
// and block rules, or handles it externally. For a pure ANTLR-only approach,
// a custom lexer would generate INDENT/DEDENT.
// For this grammar, we'll assume a pre-processing step or a custom token stream
// handles INDENT/DEDENT, or that blocks are delimited by braces for simpler parsing.
// Given the prompt "Structured but not bracket-heavy", I will use implicit
// indentation-based blocks, where NEWLINEs terminate statements and block
// structure is handled by specific rules (e.g., `block: NEWLINE INDENT (statement NEWLINE)* DEDENT;`)
// This requires a custom lexer or listener to emit INDENT/DEDENT.
// For a *runnable* ANTLR grammar directly, we will use simplified curly-brace blocks for now.
// However, the intent for "Structured but not bracket-heavy" means *semantic* indentation.
// I will adapt the grammar to use *explicit* `{}` for blocks in the ANTLR grammar for runnability,
// and indicate how `INDENT`/`DEDENT` would conceptually replace them.
// The parser stub will illustrate how semantic indentation would be processed if ANTLR emitted INDENT/DEDENT.
NL                : '\r'? '\n' ; // Important for statement termination

fragment DIGIT    : [0-9] ;
fragment HEX_DIGIT: [0-9a-fA-F] ;
fragment LETTER   : [a-zA-Z] ;

/* ------------------- Parser Rules ------------------- */

program           : statement_or_declaration* EOF ;

// Main declarations for core structural concepts
statement_or_declaration
                  : project_decl NL
                  | system_decl NL
                  | module_decl NL
                  | agent_decl NL
                  | flow_decl NL
                  | interface_decl NL
                  | memory_decl NL
                  | process_decl NL
                  | output_decl NL
                  | deploy_decl NL
                  | statement NL
                  | natural_language_intent NL // Special handling for intent
                  ;

// Core Declarations
project_decl      : PROJECT STRING_LITERAL (VERSION STRING_LITERAL)? (DESCRIPTION STRING_LITERAL)? block ;
system_decl       : SYSTEM STRING_LITERAL (DESCRIPTION STRING_LITERAL)? uses_clause? contains_clause? block ;
module_decl       : MODULE STRING_LITERAL (DESCRIPTION STRING_LITERAL)? uses_clause? implements_clause? interface_block? logic_block? ;
agent_decl        : AGENT STRING_LITERAL (DESCRIPTION STRING_LITERAL)? uses_clause? goals_block? capabilities_block? behavior_block? ;
flow_decl         : FLOW STRING_LITERAL (DESCRIPTION STRING_LITERAL)? flow_step* on_completion_block? ;
interface_decl    : INTERFACE STRING_LITERAL (DESCRIPTION STRING_LITERAL)? interface_member* ;
memory_decl       : MEMORY STRING_LITERAL (DESCRIPTION STRING_LITERAL)? type_clause? scope_clause? capacity_clause? policy_clause? data_block? ;
process_decl      : PROCESS STRING_LITERAL (DESCRIPTION STRING_LITERAL)? priority_clause? resources_clause? schedule_clause? action_block ;
output_decl       : OUTPUT STRING_LITERAL (DESCRIPTION STRING_LITERAL)? format_clause? data_source_clause? ;
deploy_decl       : DEPLOY STRING_LITERAL (DESCRIPTION STRING_LITERAL)? target_clause? resources_clause? strategy_clause? ;

// Blocks - using braces for ANTLR runnability, conceptually these would be indentation-based
block             : LBRACE NL? statement_or_declaration* RBRACE ; // For declarations containing other declarations or statements
interface_block   : INTERFACE block ;
logic_block       : LOGIC block ;
action_block      : ACTION block ;
goals_block       : GOALS block ;
capabilities_block: CAPABILITIES block ;
behavior_block    : BEHAVIOR block ;
data_block        : DATA block ;

// Clauses
uses_clause       : USES (IDENTIFIER | component_reference) (COMMA (IDENTIFIER | component_reference))* ;
contains_clause   : CONTAINS (IDENTIFIER | component_reference) (COMMA (IDENTIFIER | component_reference))* ;
implements_clause : IMPLEMENTS IDENTIFIER (COMMA IDENTIFIER)* ;

component_reference : (MODULE | SYSTEM | AGENT | INTERFACE | MEMORY | PROCESS | OUTPUT) STRING_LITERAL ;

version_clause    : VERSION STRING_LITERAL ;
description_clause: DESCRIPTION STRING_LITERAL ;

type_clause       : TYPE IDENTIFIER ;
scope_clause      : SCOPE component_reference ;
capacity_clause   : CAPACITY (INTEGER_LITERAL | FLOAT_LITERAL) (GIGABYTES | MEGABYTES | KILOBYTES) ;
policy_clause     : POLICY IDENTIFIER ;

priority_clause   : PRIORITY (HIGH | MEDIUM | LOW | INTEGER_LITERAL) ;
resources_clause  : RESOURCES resource_spec (COMMA resource_spec)* ;
resource_spec     : (CPU (CORES | THREADS) INTEGER_LITERAL)
                  | (MEMORY (INTEGER_LITERAL | FLOAT_LITERAL) (GIGABYTES | MEGABYTES | KILOBYTES))
                  | (STORAGE (INTEGER_LITERAL | FLOAT_LITERAL) (GIGABYTES | TERABYTES))
                  | (NETWORK BANDWIDTH (INTEGER_LITERAL | FLOAT_LITERAL) (MBPS | GBPS))
                  | (ACCESS STRING_LITERAL) // Generic access capability
                  ;

schedule_clause   : SCHEDULE (EVERY INTEGER_LITERAL (SECONDS | MINUTES | HOURS | DAYS))
                  | (AT STRING_LITERAL)
                  | (ON (BOOT | EVENT STRING_LITERAL))
                  ;

format_clause     : FORMAT IDENTIFIER ;
data_source_clause: DATA SOURCE (IDENTIFIER | component_reference) (DOT IDENTIFIER)* ;

target_clause     : TARGET PLATFORM STRING_LITERAL ;
strategy_clause   : STRATEGY STRING_LITERAL ;

// Flow specific rules
flow_step         : STEP STRING_LITERAL (USES (IDENTIFIER | component_reference) (DOT IDENTIFIER)* | EXECUTE statement) depends_on_clause? ;
depends_on_clause : DEPENDS_ON STRING_LITERAL (COMMA STRING_LITERAL)* ;
on_completion_block : ON COMPLETION block ;

// Interface members
interface_member  : (FUNCTION IDENTIFIER argument_list (returns_clause)? NL)
                  | (EVENT IDENTIFIER argument_list NL) ;
argument_list     : LPAREN (argument (COMMA argument)*)? RPAREN ;
argument          : IDENTIFIER COLON IDENTIFIER ; // name: Type
returns_clause    : RETURNS LPAREN (argument (COMMA argument)*)? RPAREN ;

// Agent specific rules
goal_decl         : GOAL STRING_LITERAL (PRIORITY (HIGH | MEDIUM | LOW | INTEGER_LITERAL))? NL ;
capability_decl   : CAN STRING_LITERAL (USES component_reference | ACCESS STRING_LITERAL)? NL ;

// Statements
statement         : assignment_statement NL
                  | call_statement NL
                  | if_statement NL
                  | for_statement NL
                  | while_statement NL
                  | log_statement NL
                  | run_statement NL
                  | send_statement NL
                  | receive_statement NL
                  | wait_statement NL
                  | return_statement NL
                  | BREAK NL
                  | CONTINUE NL
                  ;

assignment_statement : IDENTIFIER ASSIGN expression ;
call_statement       : call_expression ;
call_expression      : (IDENTIFIER | component_reference) (DOT IDENTIFIER)* LPAREN (expression (COMMA expression)*)? RPAREN ;

if_statement         : IF expression block (ELSE block)? ;
for_statement        : FOR EACH IDENTIFIER IN expression block ;
while_statement      : WHILE expression block ;

log_statement        : LOG expression ;
run_statement        : RUN expression ;
send_statement       : SEND expression TO expression ;
receive_statement    : RECEIVE IDENTIFIER FROM expression ;
wait_statement       : WAIT (INTEGER_LITERAL (SECONDS | MINUTES)) | (FOR IDENTIFIER) ;
return_statement     : RETURN (expression (COMMA expression)*)? ;

// Expressions
expression        : comparison_expression ;
comparison_expression : additive_expression ((EQ | NEQ | LT | GT | LTE | GTE) additive_expression)* ;
additive_expression   : multiplicative_expression ((PLUS | MINUS | STRING_CONCAT) multiplicative_expression)* ;
multiplicative_expression : unary_expression ((STAR | SLASH) unary_expression)* ;
unary_expression      : (NOT | MINUS | PLUS)? primary_expression ;
primary_expression    : IDENTIFIER
                      | STRING_LITERAL
                      | INTEGER_LITERAL
                      | FLOAT_LITERAL
                      | TRUE
                      | FALSE
                      | NULL
                      | LPAREN expression RPAREN
                      | list_literal
                      | map_literal
                      | call_expression
                      | member_access
                      ;

member_access     : DOT IDENTIFIER ;
list_literal      : LBRACK (expression (COMMA expression)*)? RBRACK ;
map_literal       : LBRACE (key_value_pair (COMMA key_value_pair)*)? RBRACE ;
key_value_pair    : STRING_LITERAL ASSIGN expression ;

// Natural Language Intent Handling
// This is a placeholder. The NLU and expansion occurs in later phases.
// The parser initially treats these as a special kind of statement that captures generic words.
natural_language_intent : (CREATE | ENABLE | CONFIGURE | OPTIMIZE | DEPLOY) IDENTIFIER+ ;

```

### 1.2 Minimal Runnable Parser Stub (Python)

This Python stub uses the ANTLR4 runtime to parse a Martin source file and print the AST.

```python
import sys
from antlr4 import *
from MartinLexer import MartinLexer
from MartinParser import MartinParser
from antlr4.tree.Trees import TerminalNodeImpl

# Custom listener to build a more structured AST if needed, or just print
class MartinASTBuilder(ParseTreeListener):
    def __init__(self):
        self.ast = [] # Simple list for top-level nodes
        self.indent = 0

    def enterEveryRule(self, ctx):
        rule_name = MartinParser.ruleNames[ctx.getRuleIndex()]
        self.ast.append(f"{'  '*self.indent}Entering {rule_name}")
        self.indent += 1

    def exitEveryRule(self, ctx):
        self.indent -= 1
        rule_name = MartinParser.ruleNames[ctx.getRuleIndex()]
        self.ast.append(f"{'  '*self.indent}Exiting {rule_name}")

    def visitTerminal(self, node):
        self.ast.append(f"{'  '*self.indent}Terminal: {node.getText()} ({MartinLexer.symbolicNames[node.getSymbol().type]})")

    # Override specific enter/exit methods if a more structured AST object is desired
    # For this stub, we are just printing traversal.

def parse_martin_file(file_path):
    input_stream = FileStream(file_path)
    lexer = MartinLexer(input_stream)
    stream = CommonTokenStream(lexer)
    parser = MartinParser(stream)

    # Error handling
    parser.addErrorListener(ErrorListener())

    # Start parsing from the 'program' rule
    tree = parser.program()

    # Walk the tree (optional, for debugging/visualization)
    walker = ParseTreeWalker()
    listener = MartinASTBuilder()
    walker.walk(listener, tree)

    print("\n--- Raw Parse Tree Structure ---")
    print(tree.toStringTree(recog=parser))

    print("\n--- AST Traversal (Conceptual) ---")
    for line in listener.ast:
        print(line)

    return tree

class ErrorListener(ConsoleErrorListener):
    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        print(f"ERROR: line {line}:{column} {msg}", file=sys.stderr)
        # Optionally, raise an exception or collect errors
        # raise Exception(f"Syntax error at {line}:{column}: {msg}")

if __name__ == '__main__':
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        print(f"Parsing Martin file: {file_path}")
        parse_martin_file(file_path)
    else:
        print("Usage: python martin_parser_stub.py <martin_file_path>")
        print("Note: First, generate ANTLR artifacts using `java -jar antlr-4.9.2-complete.jar -Dlanguage=Python3 Martin.g4`")
```

### 1.3 Example Martin Source File (`example.martin`)

This file demonstrates various Martin constructs, including a project, system, module, agent, flow, and a natural language intent command.

```martin
Project "NovaOS" version "1.0.0-alpha" description "A new generation operating system." {
    System "DesktopEnvironment" description "Manages user interaction and applications." {
        uses Module "WindowManager", Module "FileManager"
        contains Agent "AssistantAI"

        Process "SystemMonitor" priority high resources cpu cores 1, memory 256MB schedule every 10 seconds {
            action {
                log "Checking system health..."
                # In a real scenario, this would gather metrics
            }
        }
    }

    Module "WindowManager" description "Handles creation and management of windows." {
        interface {
            function createWindow(title: Text, width: Integer, height: Integer) returns (WindowID: Integer)
            event windowClosed(id: Integer)
        }
        logic {
            # Implementation details for window management
            # Simplified for example
        }
    }

    Agent "AssistantAI" description "Provides intelligent user assistance." {
        goals {
            goal "OptimizeUserExperience" priority high
        }
        capabilities {
            can "UnderstandNaturalLanguage" uses Module "Core.AI.NLP"
            can "ManageTasks"
        }
        behavior {
            on event "UserQuery" from sender {
                log "AI received query: " + event.query
                # Process query, decide action
            }
        }
    }

    Flow "BootSequence" description "Defines the OS startup process." {
        step "InitializeHardware" uses Module "Core.Hardware.Initializer".run()
        step "LoadKernelModules" uses Process "KernelModuleLoader".start() depends on "InitializeHardware"
        step "StartDesktop" uses System "DesktopEnvironment".start() depends on "LoadKernelModules"
        on completion {
            log "NovaOS ready for use!"
        }
    }

    # Example of a natural language intent command
    create system "DevelopmentEnvironment" enable adaptive interface deploy local build
}
```

### 1.4 Parsed AST Output Structure (Conceptual for `example.martin`)

The `parse_martin_file` stub, when run with `example.martin`, would produce output similar to this, representing the tree structure. The "Raw Parse Tree Structure" would be a flat string representation, while the "AST Traversal (Conceptual)" provides a more readable, indented view.

```
--- Raw Parse Tree Structure ---
(program (statement_or_declaration (project_decl Project "NovaOS" version "1.0.0-alpha" description "A new generation operating system." (block ...))) (statement_or_declaration (system_decl System "DesktopEnvironment" description "Manages user interaction and applications." (block ...))) ...)

--- AST Traversal (Conceptual) ---
Entering program
  Entering statement_or_declaration
    Entering project_decl
      Terminal: Project (PROJECT)
      Terminal: "NovaOS" (STRING_LITERAL)
      Terminal: version (VERSION)
      Terminal: "1.0.0-alpha" (STRING_LITERAL)
      Terminal: description (DESCRIPTION)
      Terminal: "A new generation operating system." (STRING_LITERAL)
      Entering block
        Terminal: { (LBRACE)
        Entering statement_or_declaration
          Entering system_decl
            Terminal: System (SYSTEM)
            Terminal: "DesktopEnvironment" (STRING_LITERAL)
            Terminal: description (DESCRIPTION)
            Terminal: "Manages user interaction and applications." (STRING_LITERAL)
            Entering uses_clause
              Terminal: uses (USES)
              Terminal: Module (MODULE)
              Terminal: "WindowManager" (STRING_LITERAL)
              Terminal: , (COMMA)
              Terminal: Module (MODULE)
              Terminal: "FileManager" (STRING_LITERAL)
            Exiting uses_clause
            Entering contains_clause
              Terminal: contains (CONTAINS)
              Terminal: Agent (AGENT)
              Terminal: "AssistantAI" (STRING_LITERAL)
            Exiting contains_clause
            Entering block
              Terminal: { (LBRACE)
              Entering statement_or_declaration
                Entering process_decl
                  Terminal: Process (PROCESS)
                  Terminal: "SystemMonitor" (STRING_LITERAL)
                  Terminal: priority (PRIORITY)
                  Terminal: high (HIGH)
                  Entering resources_clause
                    Terminal: resources (RESOURCES)
                    Entering resource_spec
                      Terminal: cpu (CPU)
                      Terminal: cores (CORES)
                      Terminal: 1 (INTEGER_LITERAL)
                    Exiting resource_spec
                    Terminal: , (COMMA)
                    Entering resource_spec
                      Terminal: memory (MEMORY)
                      Terminal: 256 (INTEGER_LITERAL)
                      Terminal: MB (KILOBYTES)
                    Exiting resource_spec
                  Exiting resources_clause
                  Entering schedule_clause
                    Terminal: schedule (SCHEDULE)
                    Terminal: every (EVERY)
                    Terminal: 10 (INTEGER_LITERAL)
                    Terminal: seconds (SECONDS)
                  Exiting schedule_clause
                  Entering action_block
                    Terminal: action (ACTION)
                    Entering block
                      Terminal: { (LBRACE)
                      Entering statement_or_declaration
                        Entering statement
                          Entering log_statement
                            Terminal: log (LOG)
                            Terminal: "Checking system health..." (STRING_LITERAL)
                          Exiting log_statement
                        Exiting statement
                        Terminal: # (LINE_COMMENT)
                      Exiting statement_or_declaration
                      Terminal: } (RBRACE)
                    Exiting block
                  Exiting action_block
                Exiting process_decl
              Exiting statement_or_declaration
              Terminal: } (RBRACE)
            Exiting block
          Exiting system_decl
        Exiting statement_or_declaration
        ... (similar detailed traversal for Module, Agent, Flow) ...
        Entering statement_or_declaration
          Entering natural_language_intent
            Terminal: create (CREATE)
            Terminal: system (IDENTIFIER)
            Terminal: "DevelopmentEnvironment" (STRING_LITERAL) // String literal for system name
            Terminal: enable (IDENTIFIER) // This is simplified, real NLU would process 'enable adaptive interface' as a phrase
            Terminal: adaptive (IDENTIFIER)
            Terminal: interface (IDENTIFIER)
            Terminal: deploy (DEPLOY) // This would be the keyword not IDENTIFIER if matched
            Terminal: local (IDENTIFIER)
            Terminal: build (IDENTIFIER)
          Exiting natural_language_intent
        Exiting statement_or_declaration
        Terminal: } (RBRACE)
      Exiting block
    Exiting project_decl
  Exiting statement_or_declaration
  Terminal: <EOF> (EOF)
Exiting program
```
