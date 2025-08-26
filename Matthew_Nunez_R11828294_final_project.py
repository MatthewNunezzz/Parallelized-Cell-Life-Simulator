#!/usr/bin/env python3
"""
=============================================================================
Title : Matthew_Nunez_R11828294_final_project.py
Description : Program executes the first 100 steps of a cellular life simulator.
Author : matthnun (R#11828294)
Date : 04/29/2024
Version : 1.0
Usage : python3 Matthew_Nunez_R11828294_final_project.py
Notes : This program has no requirements.
Python Version: 3.12.1
=============================================================================
"""
from multiprocessing import Pool
import argparse

prime_sum = {2, 3, 5, 7}
even_sum = {2, 4, 6, 8}

def main():
    #Command line takes arguments -i, -o, and -p
    parser = argparse.ArgumentParser()
    parser.add_argument('-i', type=str) # -i retrieves input file path
    parser.add_argument('-o', type=str) # -o retrieves output file path
    parser.add_argument('-p', type=int) # -p retrieves number of processes to spawn
    args = parser.parse_args()

    print("Project :: R11828294")
    
    # Open input and output files.
    # Display Error message if exception is thrown.
    try:
        in_file = open(args.i, 'r')
        out_file = open(args.o, 'w')
    except TypeError:
        print("Error - Must enter an input and output file\n")
        return
    except IOError:
        print("Error - File does not Exist\n")
        return
    
    # Assign -p argument to MAX_PROCESSES
    if(args.p):
        # If -p argument is not positive diplay Error
        if(args.p <= 0):
            print("Error - Must enter nonzero positive value for -p argument\n")
            return
        else:    
             MAX_PROCESSES = args.p
    # If no argument is provided, only one process is spawned.
    else:
        MAX_PROCESSES = 1

    matrix = []
    # Cells containing an '.' are considered dead. 
    # Cells containing an 'O' are considered alive
    char_to_binary = {".":0, "O":1} # dead = 0 and alive = 1
    
    # Read input file
    row = in_file.readline()
    while(row): 
        if(row[len(row)-1] == '\n'): # Ignore newline characters
            row = row[:-1]
        matrix_row = [] 
        # Convert each character from row into binary value and append to matrix
        for char in row:
            matrix_row = matrix_row + [char_to_binary[char]]
        matrix = matrix + [matrix_row]
        row = in_file.readline() # read next line
        
    processPool = Pool(processes=MAX_PROCESSES)
    
    row_len = len(matrix)
    col_len = len(matrix[0])
    
    # Run simulation 100 times
    for i in range(100):
        poolData = list()
        
        #Split matrix by rows and store in poolData
        for rownum in range(row_len):
            matrixData = [matrix, rownum, row_len, col_len]
            poolData.append(matrixData)
        
        # Implement multiprocessing and store results in finalData
        finalData = processPool.map(cellLifeSimulator, poolData)
        del (poolData)
        
        # Assemble finalData results into resulting matrix
        new_matrix = [[0 for i in range(col_len)] for j in range(row_len)]
        for data in finalData:
            new_matrix[data[1]] = data[0]
            
        matrix = new_matrix
    
    # Write the new matrix to output file
    for i in range(row_len):
        for j in range(col_len):
            if(matrix[i][j] == 1):
                out_file.write('O')
            else:
                out_file.write('.')
            if(j == col_len - 1) and (i != row_len - 1):
                out_file.write('\n')
    
    in_file.close()
    out_file.close()
    return

# cellLifeSimulator function decides which cells live or die
def cellLifeSimulator(matrixData): # take matrix row as argument
    matrix = matrixData[0]
    row = matrixData[1]
    row_len = matrixData[2]
    col_len = matrixData[3]
    del (matrixData)
    
    new_row = [0 for i in range(col_len)] #Initialize all cells to dead in new row
    
    top_row = row - 1
    bot_row = (row + 1) % row_len
    for col in range(col_len):
        left_col = col - 1
        right_col = (col + 1) % col_len
        alive_neighbors = 0
        # Checks if each neighboring cell is alive
        if(matrix[row][left_col] == 1):
            alive_neighbors += 1
        if(matrix[row][right_col] == 1):
            alive_neighbors += 1
        if(matrix[bot_row][col] == 1):
            alive_neighbors += 1
        if(matrix[top_row][col] == 1):
            alive_neighbors += 1
        if(matrix[bot_row][left_col] == 1):
            alive_neighbors += 1
        if(matrix[bot_row][right_col] == 1):
            alive_neighbors += 1
        if(matrix[top_row][left_col] == 1):
            alive_neighbors += 1
        if(matrix[top_row][right_col] == 1):
            alive_neighbors += 1
        # If cell is alive and has a prime number of living neighbors, then it will remain alive in new row.
        if (matrix[row][col] == 1) and (alive_neighbors in prime_sum):
            new_row[col] = 1
        # If cell is dead and has a non-zero even number of living neighbors, then it will become alive in new row.
        elif (matrix[row][col] == 0) and (alive_neighbors in even_sum):
            new_row[col] = 1
    return [new_row, row]
            
if __name__ == '__main__':
    main()