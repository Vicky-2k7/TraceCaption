// Static dependencies only. Evidence is processed inside this worker.
let generator
self.onmessage=async({data:{purpose,evidence}})=>{
 try{
  if(!generator){
   const {pipeline,env}=await import('https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1/dist/transformers.min.js')
   env.allowLocalModels=false
   env.backends.onnx.wasm.numThreads=1
   generator=await pipeline('text-generation','onnx-community/SmolLM2-135M-Instruct-ONNX-MHA',{
    device:'wasm',dtype:'q4',progress_callback:e=>{
     if(e.status==='progress'&&e.file?.endsWith('onnx'))postMessage({progress:Math.floor(e.progress)})
    }
   })
  }
  postMessage({running:true})
  const result=await generator([{role:'user',content:purpose+' Use only these facts: '+evidence+' Write one short sentence.'}],{max_new_tokens:65,do_sample:false,repetition_penalty:1.15})
  const text=result[0].generated_text.at(-1).content.trim()
  if(!text)throw Error()
  postMessage({text})
 }catch(e){postMessage({error:true})}
}

