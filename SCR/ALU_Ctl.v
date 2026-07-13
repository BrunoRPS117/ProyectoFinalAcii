module ALU_Ctl(
    input  [2:0] ALUOp,  // Ampliado a 3 bits para soportar I-Type
    input  [5:0] FNC,
    output reg [3:0] ALC
);

    always @* begin 
        case(ALUOp)
            3'b000: ALC = 4'b0010; // Suma (Instrucciones: LW, SW, ADDI)
            3'b001: ALC = 4'b0110; // Resta (Instrucciones: BEQ)
            3'b011: ALC = 4'b0000; // Compuerta AND (Instrucciones: ANDI)
            3'b100: ALC = 4'b0001; // Compuerta OR (Instrucciones: ORI)
            3'b101: ALC = 4'b0111; // Set Less Than (Instrucciones: SLTI)
            
            3'b010: // Instrucciones Tipo R (Dependen del campo funct/FNC)
                case (FNC)
                    6'b100000: ALC = 4'b0010; // add
                    6'b100010: ALC = 4'b0110; // sub
                    6'b100100: ALC = 4'b0000; // and
                    6'b100101: ALC = 4'b0001; // or
                    6'b101010: ALC = 4'b0111; // slt
                    6'b100111: ALC = 4'b1100; // nor
                    default:   ALC = 4'b1111; // Prevención de latches
                endcase
                
            default: ALC = 4'b1111; // Prevención de latches
        endcase
    end
endmodule
