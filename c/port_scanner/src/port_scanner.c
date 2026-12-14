#include <stdio.h>
#include <stdlib.h>
#include <string.h> // Biblioteca necessária para funções como o strcat.
#include <ctype.h> // Biblioteca necessária para funções como o isalnum.
#define MAX_PORTS  100 // Definindo um limite de portas para o programa.

// Aceita apenas letras, números, ponto, hífen e dois-pontos (IPv4, IPv6 e nomes de host).
// Recusa host vazio ou começando com hífen, para não ser interpretado como opção do nc.
static int host_valido(const char *host){
    if (host[0] == '\0' || host[0] == '-'){
        return 0;
    }

    for (size_t i = 0; host[i] != '\0'; i++){
        unsigned char c = (unsigned char)host[i];
        if (!isalnum(c) && c != '.' && c != '-' && c != ':'){
            return 0;
        }
    }

    return 1;
}

int main(void){

    int port[MAX_PORTS];
    int total_ports = 0;
    char ip[100];
    float ver = 1.2;
    char command[500] = "";
    char porta_text[20];

    printf("Port Scanner - By thpaes.cybersec\n");
    printf("Scan version: %.1f \n",ver);
    printf("Type the host: ");

    if (scanf("%99s",ip) != 1 || !host_valido(ip)){ // Confere se a leitura funcionou e se o host é válido.
        printf("Invalid host.\n");
        return 1;
    }

    snprintf(command, sizeof(command),"nc -zv %s", ip); // snprintf sendo usado para montar uma parte do comando contendo o ip e gravando na variável command.
    printf("Now enter the ports do you wanna scan (Type 0 to finish) \n");

    while(total_ports < MAX_PORTS){ // Repete até o limite máximo de portas ser atingido ou parado pelo usuário.
        int lido;

        printf("port number %d: ", total_ports + 1);
        lido = scanf("%d",&port[total_ports]);

        if (lido == EOF){ // Fim da entrada: para de ler portas.
            break;
        }

        if (lido != 1){ // Entrada que não é número: descarta a linha e pede de novo.
            int c;
            while ((c = getchar()) != '\n' && c != EOF){
            }
            printf("Invalid port, try again.\n");
            continue;
        }

        if (port[total_ports] == 0){ // Se a porta digitada for ZERO, o while é interrompido.
            break;
        }

        if (port[total_ports] < 1 || port[total_ports] > 65535){ // Só aceita portas de 1 a 65535.
            printf("Invalid port, try again.\n");
            continue;
        }

        snprintf(porta_text, sizeof(porta_text), " %d", port[total_ports]); // Grava o valor da porta com um espaço intencional.

        if (strlen(command) + strlen(porta_text) >= sizeof(command)){ // Confere se a porta ainda cabe no comando.
            printf("Port limit reached for this command.\n");
            break;
        }

        strcat(command,porta_text); // strcat unindo os pedaços do comando final gravado na variável command.

        total_ports++; // Volta ao começo do while para o armazenamento de mais portas.
    }

    if (total_ports == 0){ // Verifica o valor da variável total_ports e se for zero, fecha o programa.
        printf("No ports to scan, exiting.\n");
        return 0;
    }

    printf("\nScanning Host %s...\n",ip);
    printf("Executing command: %s\n\n", command);

    if (system(command) == -1){ // Executa o comando final montado e confere se foi possível executá-lo.
        printf("Could not run the scan command.\n");
        return 1;
    }

    return 0;
}
