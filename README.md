 <h1 align="center"> Lexically </h1>


   <img width="1678" height="862" alt="image" src="https://github.com/user-attachments/assets/3ee48bcc-b61e-4e94-b17d-d8afd6b695ee" />


   

  <p align="center">
    <strong> A Python project that builds a lexical analyzer from token definitions and shows every step of the construction: from an NFA with ε-transitions, through a DFA, down to a minimized DFA. It then tokenizes any block of code with the resulting automaton </strong>
  </p>


</div>

<br />



</div>

---

##  Features

-  **Token definitions as data**: each token is a name plus a list of (characters, repeats) pieces.
  
-  **Full construction pipeline from scratch**:
  1) Union of all token automata with ε-transitions
  2) ε-removal (NFA without ε)
  3) Subset construction (NFA → DFA)
  4) Partition-refinement minimization (DFA → minimal DFA)
     
-  **Longest-match tokenizer** that runs on the minimized DFA, reports line and column for every token, and marks unrecognized characters as ERROR.

   <img width="1789" height="601" alt="image" src="https://github.com/user-attachments/assets/a7a4c586-f9f9-48ec-a136-a0cf68461e5d" />


-  **Streamlit UI**

-  **Automata built only from the custom made tokens**

---

 <h1 align="center"> EXAMPLE :  </h1>

<div align="center">

 <h2 align="center"> Input :  </h2>


```bash
for (i = 0 , i < 5 ,  i = i + 1)
if (x < 25) {

   x = x + 1
}
else {

x = 0
}
```


 <h2 align="center"> Output :  </h2>

</br>

**1) DFA Transition table and NFA graph :**
   
<img width="885" height="505" alt="image" src="https://github.com/user-attachments/assets/cf453939-1e83-405a-8247-df0ff2e41908" />
</br>



<img width="653" height="852" alt="image" src="https://github.com/user-attachments/assets/da1c3995-5e2b-42f6-9625-a0cd55aef6cf" />
</br>

**2) Minimized DFA table and graph :**

  <img width="896" height="500" alt="image" src="https://github.com/user-attachments/assets/bdf94f9b-329a-461c-a977-be888e19f01a" />
  </br>



  <img width="1203" height="855" alt="image" src="https://github.com/user-attachments/assets/19049ca6-0c7f-4f6d-90e3-2b139af6a43b" />
  </br>


**3) Subset construction table :**
</br>

   <img width="873" height="518" alt="image" src="https://github.com/user-attachments/assets/743798e7-db2e-41aa-9d9a-c737f785adba" />
   </br>

**4) State merging table :**
</br>

 <img width="902" height="509" alt="image" src="https://github.com/user-attachments/assets/9591a57e-8e83-49d3-8f45-46e0cce6328d" />
</br>





  </div>




---
### Prerequisites

- **NONE** if you want to use the hoster (view website section on top of the page)
- If you want to run locally (for custom tokens) :
- **Language:** Python 3.14
- **Libraries:** Streamlit and Graphviz (latest versions)

##  Getting Started

```bash
pip install streamlit

pip install graphviz

streamlit run UI.py
```
