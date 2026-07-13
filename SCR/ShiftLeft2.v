module ShiftLeft2(
    input [31:0] in,
    output [31:0] out
);
    // Realiza el corrimiento a la izquierda de 2 bits (multiplica por 4)
    assign out = {in[29:0], 2'b00};
endmodule