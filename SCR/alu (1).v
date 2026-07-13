module alu (ALUctl, A, B, ALUOut, Zero);
    input [3:0] ALUctl;
    input [31:0] A, B;
    output reg [31:0] ALUOut;
    output Zero;
    
    assign Zero = (ALUOut == 0); // Zero es verdadero si ALUOut es 0
    
    // Usar @(*) incluye automáticamente ALUctl, A y B
    always @(*) begin 
        case (ALUctl)
            // Cambiamos "<=" por "=" y especificamos el tamaño de los bits
            4'd0:  ALUOut = A & B;
            4'd1:  ALUOut = A | B;
            4'd2:  ALUOut = A + B;
            4'd6:  ALUOut = A - B;
            4'd7:  ALUOut = A < B ? 32'd1 : 32'd0;
            4'd12: ALUOut = ~(A | B); // Resultado NOR
            default: ALUOut = 32'd0;
        endcase
    end
endmodule