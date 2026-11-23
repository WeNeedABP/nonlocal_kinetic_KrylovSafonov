# A stopped native entropy-floor criterion

Date: 22 November 2026. Author: `/root`.
Identifier: **SNC35**. Status: conditional closing criterion with a complete
stopping proof; the combined physical-current/copy premise remains open.

## 1. Actual native family and fixed parameters

Use NCF35, exact `6e9d78fadc0ca0422e358a267e57f2a5f27a593c`, and its
independent audit `e86f8b7ccf840c61fc87d7c53d02d7b594bcae86`.
Normalize the DCC base mass to one. Fix 0<p<=1/4, L_0>0, a fixed
calendar horizon T>0 permitted by the source construction, and the SAME
nondegenerate coarse Gaussian covariance family as k changes.

For each large native cap H, choose k>=1/p and put beta=kp/H. The actual
power entropy E(t) satisfies 0<E(t)<=1 before its fine face. Its coarse
value is bounded below by a positive constant e_* independent of H,k,
after choosing the classical stage last. Native zero birth supplies this
bound; arbitrary positive initial gray reservoirs do not.

Write q=beta c_phi/(2 log 2) and tau=T-t. NCF gives

    E(t)<=C_(beta,p) tau^(q/sigma).                 (S1)

Any fixed scale normalization of tau can be incorporated in the constant.
The explicit NCF constant, at fixed p and fixed observer amplitudes,
obeys

    log C_(beta,p)<=C_p[1+beta+beta log(1+beta)]     (S2)

after increasing a fixed structural C_p. This constant is not claimed
uniform in beta; its growth is retained in the stopping estimate.

## 2. Only an entropy-floor current estimate is needed

Suppose the following EXTRA premise is established for the ACTUAL native
history, with all field reactions, original receivers, base current and
Gaussian covariance copy included: whenever E(t)>=exp(-L_0 k),

    E'(t)>=-gamma(p,L_0,k) E(t)/tau
       -(2kp C/H)E(t)^(1-1/(kp)).                  (S3)

The inequality may be understood in the integrated sense on each closed
terminal-time band. No premise is made once E falls below this floor.

Assume for fixed p,L_0

    gamma(p,L_0,k)[1+log(1+k)]/k ->0              (S4)

as k tends to infinity. A structural bound gamma<=C_(p,L_0) k^theta
for any theta<1 is sufficient. Bare gamma=o(k), without a logarithmic
margin, is not enough for the argument below because C_(beta,p) grows.

The same conclusion holds if the right side of S4 includes an additive
o(1) after multiplication by each fixed H. Equivalently, for each large
fixed H one needs a k with gamma(H+log(1+k))/k small enough.

## 3. The first crossing occurs before an explicit logarithmic age

For k sufficiently large, E(0)>exp(-L_0k). S1 implies E(t)->0 as t->T,
so continuity gives a first crossing t_*<T with

    E(t_*)=exp(-L_0k),
    E(t)>=exp(-L_0k) for 0<=t<=t_*.

The actual fixed-stage Gaussian pairings are continuous; an equivalent
first-crossing argument applies to their continuous integrated versions.
At the crossing, S1 gives

    log(T/tau_*)
       <=log T+(sigma/q)[L_0 k+log C_(beta,p)]
       <=C_(p,L_0,T)[H+log(1+k)+1]                 (S5)

for H>=1 and beta=kp/H>=1, with structural observer constants retained.
The final bound follows from S2 and k/beta=H/p. The term log T can
be replaced by its positive part when an upper bound is desired.

Thus the native fine-face estimate bounds the logarithmic time of the
FIRST floor crossing. It is not necessary to integrate an estimate past
that crossing or to discard the floor endpoint.

## 4. The stopping contradiction

Set F=E^(1/(kp)). On the interval up to t_*, the exact scalar source
interpolation and S3 imply

    F'>=-(gamma/(kp tau))F-2C/H.

Since 0<F<=1, integration gives the elementary bound

    E(0)^(1/(kp))-exp(-L_0/p)
       <=(gamma/(kp))log(T/tau_*)+2CT/H.            (S6)

No singular integral is extended to tau=0. The left endpoint at t_*
is exactly exp(-L_0/p), and has not been set to zero.

First choose H so large that 2CT/H is less than one quarter of
1-exp(-L_0/p). Then, keeping H fixed, choose k large enough that S4--5
make the first right-side term smaller than another quarter of that
same gap, and E(0)^(1/(kp)) is sufficiently close to one. Choose the
classical native stage afterward, with its birth and scalar source
errors smaller than the remaining strict margins. This contradicts S6.

Consequently the original native contradiction family cannot exist if
S3--4 are proved on its stated histories. The exact sharp-reduction
antecedents, rather than a new target or a new coefficient class, are
those retained by NCF/ZBU in this repository.

## 5. Precisely what is already supplied, and what is missing

EFS35, `contact_entropy_floor_sublinear_power_current.md`, exact
`f2666506fbfa5da5452349a1b9bd1f551245c013`, independently audited at
`5d82b07fca7a939065f5ade320ab3c9e2649c60f`, proves a genuine all-mark
PHYSICAL adverse-current bound of size

    C_(p,L_0) k^(1-sigma/2) kappa^sigma E

on exactly this entropy floor. For a fixed kinetic Gaussian covariance,
kappa^sigma is comparable to 1/tau, so this physical term satisfies
the strict sublinear condition S4 at every 0<sigma<2.

EFS does NOT include the covariance-copy decrease. Its crude joint
Gaussian moment bound leaves that copy of order k E/tau, which does
not satisfy S4. JNR/FHR retains genuine positive source reserves, but
the complementary source and copy comparison has not been closed on
the full entropy floor. RFC/CFC cancels a passive constant-floor copy;
the actual field reactions prevent importing that cancellation here.

The concrete next proof obligation is therefore S3 on
E>=exp(-L_0k), with a combined loss satisfying S4. This is weaker than
requiring a relative current estimate at arbitrarily tiny entropy.
It remains an unresolved mathematical obligation, not an established
consequence of the existing cap source bounds.
