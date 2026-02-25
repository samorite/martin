grammar Martin;

program: statement* EOF;

statement
    : projectDecl
    | systemDecl
    | moduleDecl
    | agentDecl
    | interfaceDecl
    | flowDecl
    | memoryDecl
    | processDecl
    | outputDecl
    | deployDecl
    | directiveStmt
    | NEWLINE
    ;

projectDecl: PROJECT name block? ;

systemDecl: SYSTEM name block ;

moduleDecl: MODULE name block ;

agentDecl: AGENT name block ;

interfaceDecl: INTERFACE name block ;

flowDecl: FLOW name ':' flowExpr ';'? ;

memoryDecl: MEMORY name block ;

processDecl: PROCESS name block ;

outputDecl: OUTPUT name (':' value)? ';'? ;

deployDecl: DEPLOY value (block | ';')? ;

directiveStmt: VERB phrase (block | ';')? ;

block: '{' statement* '}' ;

flowExpr: endpoint (ARROW endpoint)* ;
endpoint: IDENTIFIER | STRING ;

phrase: (IDENTIFIER | STRING | NUMBER | WORD)+ ;

name: IDENTIFIER | STRING ;
value: STRING | NUMBER | IDENTIFIER ;

// Lexer
PROJECT: [pP][rR][oO][jJ][eE][cC][tT];
SYSTEM: [sS][yY][sS][tT][eE][mM];
MODULE: [mM][oO][dD][uU][lL][eE];
AGENT: [aA][gG][eE][nN][tT];
INTERFACE: [iI][nN][tT][eE][rR][fF][aA][cC][eE];
FLOW: [fF][lL][oO][wW];
MEMORY: [mM][eE][mM][oO][rR][yY];
PROCESS: [pP][rR][oO][cC][eE][sS][sS];
OUTPUT: [oO][uU][tT][pP][uU][tT];
DEPLOY: [dD][eE][pP][lL][oO][yY];

VERB: [A-Za-z]+ ;
WORD: [A-Za-z]+ ;

ARROW: '->' ;
COLON: ':' ;
SEMICOLON: ';' ;
LBRACE: '{' ;
RBRACE: '}' ;
LPAREN: '(' ;
RPAREN: ')' ;
LBRACK: '[' ;
RBRACK: ']' ;
COMMA: ',' ;

IDENTIFIER: [a-zA-Z_][a-zA-Z0-9_\-]* ;
STRING: '"' (~["\\] | '\\' .)* '"' ;
NUMBER: [0-9]+ ('.' [0-9]+)? ;

COMMENT: '#' ~[\r\n]* -> skip ;
LINE_COMMENT: '//' ~[\r\n]* -> skip ;
WS: [ \t\r\n]+ -> skip ;
