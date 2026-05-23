import sys
import warnings
from tpm2_pytss import ESAPI, TPM2_ALG

# Suppress the DeprecationWarnings from the cryptography library
warnings.filterwarnings("ignore", category=DeprecationWarning)

def hello_tpm():
    print("--- Connecting to TPM using ESAPI ---")
    
    try:
        # ESAPI handles the connection to /dev/tpmrm0
        with ESAPI() as ctx:
            
            # 1. Get Random Data
            # ctx.get_random returns a TPM2B_DIGEST object (C structure)
            rand_data = ctx.get_random(16)
            # Convert C structure to Python bytes, then to hex
            print(f"TPM Randomness: {bytes(rand_data).hex()}")

            # 2. Read PCR 0 (BIOS/Firmware Measurement)
            # pcr_read returns (update_counter, pcr_selection, pcr_values)
            _, _, pcr_values = ctx.pcr_read(TPM2_ALG.SHA256, [0])
            
            # pcr_values[0] is also a C structure. Convert to bytes first.
            pcr_0_val = bytes(pcr_values[0])
            print(f"PCR 0 (SHA256): {pcr_0_val.hex()}")
            
            print("\nSuccess! The hardware TPM is responding correctly.")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    hello_tpm()
