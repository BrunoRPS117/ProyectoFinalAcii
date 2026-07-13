module unidadctl(
    input      [5:0] OpCode,
    output reg       RegDst,
    output reg       Jump,
    output reg       Branch,
    output reg       MemRead,
    output reg       MemtoReg,
    output reg [2:0] ALUOp,  // ¡Actualizado a 3 bits!
    output reg       MemWrite,
    output reg       ALUScr,
    output reg       RegWrite
);

    always @(*) begin 
        case (OpCode)
            // =========================================================
            // INSTRUCCIONES ORIGINALES
            // =========================================================
            
            6'b000000: // Tipo R (add, sub, and, or, slt)
                begin 
                    RegDst   = 1'b1;  Jump     = 1'b0;  Branch   = 1'b0;
                    MemRead  = 1'b0;  MemtoReg = 1'b0;  MemWrite = 1'b0;
                    ALUScr   = 1'b0;  RegWrite = 1'b1;
                    ALUOp    = 3'b010; // 010 indica "Revisa el campo funct"
                end
                
            6'b100011: // lw (Load Word)
                begin
                    RegDst   = 1'b0;  Jump     = 1'b0;  Branch   = 1'b0;
                    MemRead  = 1'b1;  MemtoReg = 1'b1;  MemWrite = 1'b0;
                    ALUScr   = 1'b1;  RegWrite = 1'b1;
                    ALUOp    = 3'b000; // Suma (para calcular dirección base + offset)
                end
                
            6'b101011: // sw (Store Word)
                begin
                    RegDst   = 1'b0;  Jump     = 1'b0;  Branch   = 1'b0;
                    MemRead  = 1'b0;  MemtoReg = 1'b0;  MemWrite = 1'b1;
                    ALUScr   = 1'b1;  RegWrite = 1'b0;
                    ALUOp    = 3'b000; // Suma (para calcular dirección base + offset)
                end
                
            6'b000100: // beq (Branch on Equal)
                begin
                    RegDst   = 1'b0;  Jump     = 1'b0;  Branch   = 1'b1;
                    MemRead  = 1'b0;  MemtoReg = 1'b0;  MemWrite = 1'b0;
                    ALUScr   = 1'b0;  RegWrite = 1'b0;
                    ALUOp    = 3'b001; // Resta (para comparar si son iguales)
                end
                
            6'b000010: // j (Jump incondicional)
                begin
                    RegDst   = 1'b0;  Jump     = 1'b1;  Branch   = 1'b0;
                    MemRead  = 1'b0;  MemtoReg = 1'b0;  MemWrite = 1'b0;
                    ALUScr   = 1'b0;  RegWrite = 1'b0;
                    ALUOp    = 3'b000; // No importa para el salto, se deja en suma
                end

            // =========================================================
            // NUEVAS INSTRUCCIONES INMEDIATAS (I-TYPE)
            // =========================================================

            6'b001000: // addi (Add Immediate)
                begin
                    RegDst   = 1'b0;  Jump     = 1'b0;  Branch   = 1'b0;
                    MemRead  = 1'b0;  MemtoReg = 1'b0;  MemWrite = 1'b0;
                    ALUScr   = 1'b1;  RegWrite = 1'b1;
                    ALUOp    = 3'b000; // Ordena a la ALU hacer una Suma
                end

            6'b001100: // andi (And Immediate)
                begin
                    RegDst   = 1'b0;  Jump     = 1'b0;  Branch   = 1'b0;
                    MemRead  = 1'b0;  MemtoReg = 1'b0;  MemWrite = 1'b0;
                    ALUScr   = 1'b1;  RegWrite = 1'b1;
                    ALUOp    = 3'b011; // Ordena a la ALU hacer un AND
                end

            6'b001101: // ori (Or Immediate)
                begin
                    RegDst   = 1'b0;  Jump     = 1'b0;  Branch   = 1'b0;
                    MemRead  = 1'b0;  MemtoReg = 1'b0;  MemWrite = 1'b0;
                    ALUScr   = 1'b1;  RegWrite = 1'b1;
                    ALUOp    = 3'b100; // Ordena a la ALU hacer un OR
                end

            6'b001010: // slti (Set Less Than Immediate)
                begin
                    RegDst   = 1'b0;  Jump     = 1'b0;  Branch   = 1'b0;
                    MemRead  = 1'b0;  MemtoReg = 1'b0;  MemWrite = 1'b0;
                    ALUScr   = 1'b1;  RegWrite = 1'b1;
                    ALUOp    = 3'b101; // Ordena a la ALU hacer un SLT
                end
                
            // =========================================================
            // CASO POR DEFECTO
            // =========================================================
            default: // Prevención de Latches
                begin
                    RegDst   = 1'b0;  Jump     = 1'b0;  Branch   = 1'b0;
                    MemRead  = 1'b0;  MemtoReg = 1'b0;  MemWrite = 1'b0;
                    ALUScr   = 1'b0;  RegWrite = 1'b0;
                    ALUOp    = 3'b000; 
                end
        endcase
    end
endmodule