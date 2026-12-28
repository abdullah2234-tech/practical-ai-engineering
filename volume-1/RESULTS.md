[Course home](README.md) · [Reproduction commands](projects/README.md)

# Experimental record

CPU · Linux · Python 3.12.16 · NumPy 2.3.5 · PyTorch 2.16.0+cpu. All weights were created locally. No weight files are distributed.

| Configuration | Trainable parameters | Updates executed | Interpretation |
| --- | ---: | ---: | --- |
| check | 42,880 | 5, plus separate restart runs | Execution and resume test |
| desk | 867,072 | 400 | Selected step 200 by development loss |
| medium | 25,613,312 | 30 | Short training exercise. Full dev loss 2.05248 nats per byte |
| large | 128,762,880 | 1 | Execution only. Checkpoints total 2,060,470,341 bytes |

The check model reached the same final CPU tensors after 10 uninterrupted updates and two calls of 5 updates with plan 10, seed 23 and one CPU thread. The desk model trained on 144 generated lines. Its 48 development and 48 test lines use different objects but the same sentence patterns. The simple bigram baseline gave 3.80672 development bits per byte. The desk model gave 2.04658. Its exact test completion count was 47 of 48, including a failure on “this list is broken” that yielded “filte filt” instead of “fix”. These observations do not measure open conversation or software development ability.

The supervised extension uses the selected desk model and scores only reply bytes, including the newline. The initial answer loss was 0.08821 and the final value was 0.01862. Do not compare this objective directly with whole-stream loss. The test set was already open before this additional experiment.

## Desk training record

~~~text
Parameters 867072 bytes/update 512
Start 0 dev 5.65986
50 dev 1.99911 bytes/s 8567
100 dev 1.77571 bytes/s 8715
150 dev 1.55921 bytes/s 9037
200 dev 1.41858 bytes/s 9154
Parameters 867072 bytes/update 512
Start 200 dev 1.41858
250 dev 1.47305 bytes/s 8312
300 dev 1.47987 bytes/s 8553
350 dev 1.47563 bytes/s 8705
400 dev 1.50176 bytes/s 8766
dev step 200 nats 1.41858 bits/byte 2.04658
my window is broken ->  'fix'
test step 200 nats 1.29255 bits/byte 1.86476
my window is broken ->  'fix'
~~~

## Medium run

~~~text
Parameters 25613312 bytes/update 256
Start 0 dev 5.64933
3 dev 3.27774 bytes/s 184
Parameters 25613312 bytes/update 256
Start 3 dev 3.27774
10 dev 2.51435 bytes/s 305
20 dev 2.22049 bytes/s 301
30 dev 2.10298 bytes/s 294
dev step 30 nats 2.05248 bits/byte 2.9611
my window is broken ->  'fild'
~~~

## Large execution check

~~~text
Parameters 128762880 bytes/update 1024
Start 0 dev 5.6966
1 dev 4.31271 bytes/s 52
~~~

## Answer-only training

~~~text
0 0.08821 'build'
5 0.04748 'build'
10 0.03243 'build'
15 0.02276 'build'
20 0.01862 'build'
~~~

Hardware speed varies. The local gradient-averaging check agreed to within 0.000001. The environment did not permit a two-process Gloo connection. Distributed training, CUDA, BF16, Windows and macOS were not verified. The book includes the optional commands for these environments.
