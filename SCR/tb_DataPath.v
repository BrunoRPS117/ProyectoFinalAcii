`timescale 1ns / 1ps

module tb_DataPath();

    // =========================================================
    // 1. Declaración de señales
    // =========================================================
    reg clk;
    reg rst;

    // =========================================================
    // 2. Instanciación del DataPath (Device Under Test)
    // =========================================================
    DataPath dut (
        .clk(clk),
        .rst(rst)
    );

    // =========================================================
    // 3. Generación del Reloj (Clock)
    // =========================================================
    // Invierte el valor de 'clk' cada 5 unidades de tiempo
    // Periodo total = 10 unidades de tiempo (100 MHz si es 1ns)
    always #5 clk = ~clk;

    // =========================================================
    // 4. Bloque de Estímulos y Control
    // =========================================================
    initial begin
        // Generación de archivos VCD para ver las formas de onda (waveforms)
        $dumpfile("simulacion_datapath.vcd");
        $dumpvars(0, tb_DataPath);

        // Inicialización
        clk = 0;
        
        // Aplicar Reset activo (El PC se pondrá en 0 y los registros limpios)
        rst = 1;
        #20; // Esperar 2 ciclos de reloj
        
        // Liberar Reset (El procesador arranca la ejecución)
        rst = 0;

        // Dejar que el procesador corra libremente
        #1000; 

        // Finalizar la simulación
        $finish;
    end

endmodule