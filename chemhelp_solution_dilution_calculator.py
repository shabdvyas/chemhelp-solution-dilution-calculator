def dilute(c1,c2,v2): return c1,c2*v2/c1
def main():
    print("Make 500 mL of 0.1 M from 1 M stock: take",0.1*500/1,"mL stock, add water to 500 mL")
    conc=1.0
    print("Serial 1:10 dilution series:")
    for step in range(1,7):
        conc/=10; print(f" step {step}: {conc:g} M")
    for name,mw,molarity,vol_l in [("NaCl",58.44,0.9,1),("Glucose",180.16,0.1,0.5),("NaOH",40.0,0.1,1)]:
        print(f"Prepare {vol_l} L of {molarity} M {name}: weigh {mw*molarity*vol_l:.2f} g")
if __name__=="__main__": main()
