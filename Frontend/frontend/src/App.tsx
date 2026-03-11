import { useState } from "react"

function App(){

 const [file,setFile] = useState<File | null>(null)
 const [email,setEmail] = useState("")

 const handleSubmit = async () => {

  if(!file){
    alert("Please upload a file")
    return
  }

  const formData = new FormData()

  formData.append("file",file)
  formData.append("email",email)

  await fetch("http://localhost:8000/analyze",{
    method:"POST",
    body:formData
  })

  alert("Summary sent to email!")

 }

 return(

  <div>

    <h1>Sales Insight Automator</h1>

    <input
      type="file"
      onChange={(e)=>setFile(e.target.files?.[0] || null)}
    />

    <input
      type="email"
      placeholder="enter email"
      onChange={(e)=>setEmail(e.target.value)}
    />

    <button onClick={handleSubmit}>
      Analyze Data
    </button>

  </div>

 )

}

export default App