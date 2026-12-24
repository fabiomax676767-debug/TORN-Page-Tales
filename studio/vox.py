import sherpa_onnx as so, numpy as np, soundfile as sf, os
B=os.environ.get("STUDIO_BUILD","/home/claude/build")+"/models/"
S=B+"sherpa-onnx-supertonic-tts-int8-2026-03-06/"; P=B+"sherpa-onnx-pocket-tts-2026-01-26/"; A=B+"sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/"
S3=B+"sherpa-onnx-supertonic-3-tts-int8-2026-05-11/"; A3=B+"sherpa-onnx-nemo-parakeet-tdt-0.6b-v3-int8/"
def super_(S=S): 
    m=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(S+"duration_predictor.int8.onnx",S+"text_encoder.int8.onnx",S+"vector_estimator.int8.onnx",S+"vocoder.int8.onnx",S+"tts.json",S+"unicode_indexer.bin",S+"voice.bin"),num_threads=2); return so.OfflineTts(so.OfflineTtsConfig(model=m))
def pocket_():
    m=so.OfflineTtsModelConfig(pocket=so.OfflineTtsPocketModelConfig(P+"lm_flow.onnx",P+"lm_main.onnx",P+"encoder.onnx",P+"decoder.onnx",P+"text_conditioner.onnx",P+"vocab.json",P+"token_scores.json"),num_threads=2); return so.OfflineTts(so.OfflineTtsConfig(model=m))
def super3_(): return super_(S3)
def asr_(lang="en"):
    A=globals()["A"] if lang=="en" else A3
    return so.OfflineRecognizer.from_transducer(encoder=A+"encoder.int8.onnx",decoder=A+"decoder.int8.onnx",joiner=A+"joiner.int8.onnx",tokens=A+"tokens.txt",num_threads=2,model_type="nemo_transducer")
def say_super(t,txt,sid,speed=1.0,steps=12,lang="en"):
    g=so.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=steps; g.extra={"lang":lang}; a=t.generate(txt,g); return np.array(a.samples,np.float32),a.sample_rate
def say_pocket(t,txt,ref,rsr,steps=8,speed=1.0,temp=None,seed=None):
    g=so.GenerationConfig(); g.reference_audio=ref; g.reference_sample_rate=rsr; g.num_steps=steps; g.speed=speed; ex={"max_reference_audio_len":"12"}
    if temp: ex["temperature"]=str(temp)
    if seed is not None: ex["seed"]=str(seed)
    g.extra=ex; a=t.generate(txt,g); return np.array(a.samples,np.float32),a.sample_rate
def hear(r,x,sr):
    s=r.create_stream(); s.accept_waveform(sr,x); r.decode_stream(s); return s.result
