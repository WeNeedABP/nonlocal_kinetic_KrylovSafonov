# Velocity-noise averaging lets the actual self-reset pay a transport factor

Date: 2026-11-17 UTC. Author: /root/challenge_geometry.
Identifier: **VSA26**, version 1.
Status: proved same-population transport-plus-reset estimate.
The residual physical velocity current is not paid.

This uses the ORDINARY actual law and its own true constant-rate product
reset. It does not replace the old-parent source of a seeded recent law
by a self-source. A revealed average of independent Gaussian velocity
noise variances converts a velocity Fisher factor into the actual reset
damping. With an independent Student position observation the resulting
transport/source clock is linear in the observed Brier risk, uniformly
in the small spatial observation scale.

## 1. Same law, source, and observation

Let \(\mu_t\) be a probability law of the actual kinetic process and an
immutable bit \(I\). Retain all original physical jumps and canonical
natural drift. Suppose, as in NLA, that its full natural generator
contains the genuine constant-rate channel
\[
 a_*(\Pi-{\rm Id}),\qquad
 (\Pi f)(x,v)=\int\eta(v')f(x,v')\,dv',\qquad a_*>0.
                                                               \tag{VSA1}
\]
In a forward equation, separate this marked channel from the residual
velocity generator. Its exact source is
\[
 a_*(B_t-\mu_t),\qquad
 B_t(dI,dx,dv)=\mu_{t,I,X}(dI,dx)\eta(v)\,dv.             \tag{VSA2}
\]
The residual generator, including its correct compensation, is kept.
There is no second addition of the same marked reset.

At a fixed physical time observe
\[
 Y=X+\epsilon Z_x,\qquad Z=V+\sqrt b\,N_v,              \tag{VSA3}
\]
where \(N_v\) is a standard \(d\)-dimensional Gaussian and \(Z_x\) has
density
\[
 k(z)=c_{d,p}(1+|z|^2)^{-p},\qquad p>d/2 .
                                                               \tag{VSA4}
\]
The noises are independent of one another and of the full actual law.
They observe the RAW position and RAW velocity, with no focal shear.
Write \(m_b,n_b=m_bu_b\) for the total and bit-weighted output densities,
and \(m_X,u_X\) for the corresponding position-only output quantities.
Define
\[
 r_b=E(I-u_b(Y,Z))^2,\quad r_X=E(I-u_X(Y))^2,\quad
 q_b=r_X-r_b,
\]
\[
 J_b=\int m_{B,b}(u_b-u_X)^2,\qquad
 I_{x,b}=\int m_b|\nabla_yu_b|^2,\quad
 I_{v,b}=\int m_b|\nabla_zu_b|^2 .                     \tag{VSA5}
\]
In particular
\[
 q_b=\int m_b(u_b-u_X)^2\ge0.                          \tag{VSA6}
\]
The source output factorizes exactly:
\(m_{B,b}(y,z)=m_X(y)(\eta*\gamma_b)(z)\) and
\(u_{B,b}(y,z)=u_X(y)\).

Take \(b\) uniformly distributed on \((0,B)\), independently of all
variables, and REVEAL its value to the observer. Thus the actual Bayes
risk of the enlarged observation is
\[
 \bar r=\frac1B\int_0^B r_b\,db,\qquad
 \bar q=\frac1B\int_0^B q_b\,db,\qquad
 \bar J=\frac1B\int_0^B J_b\,db.                        \tag{VSA7}
\]
It is not the risk of an unobserved Gaussian-mixture kernel.
The noise scales \(\epsilon,B\) are fixed during each physical-current
calculation below. Section 6 records their additional moving-scale terms.

## 2. Exact reverse transport and self-reset currents

At fixed scales, write reverse physical time as \(-\partial_t\).
The kinetic transport contribution to the derivative of \(r_b\) is
\[
 T_b=2b\int m_b\nabla_yu_b\cdot\nabla_zu_b.             \tag{VSA8}
\]
Indeed the observed total and colored transport fluxes are
\(E[VK]\) and \(E[IVK]\). The Gaussian velocity score gives
\[
 E[(I-u_b)V K]
   =b(\nabla_zn_b-u_b\nabla_zm_b)
   =b m_b\nabla_zu_b.
                                                               \tag{VSA9}
\]
Differentiating the perspective \(n_b^2/m_b\) in the observed
continuity equations proves VSA8, with the opposite sign for the
physical-time Brier derivative. This uses no Gaussian position noise.

The exact reverse self-reset source is RSO5:
\[
 S_b=-a_*(q_b+J_b).                                    \tag{VSA10}
\]
The incoming loss is evaluated at the CURRENT predictor \(u_b\);
the refit \(J_b\) has not been dropped or replaced by its own source
posterior. Formula VSA10 is specific to VSA2. A seeded recent
population with source \(\Pi\mu_t\) generally does not satisfy it.

The identities are first read at positive noise variances with
localization. The actual NLA population has the first velocity moment
needed for its transport flux. Alternatively, the same calculation
applies to any finite-moment actual law having VSA1--2. No spatial
density or coefficient derivative is needed.

## 3. Variance convention and the full zero-variance boundary

Our Gaussian has covariance \(bI_d\), so
\(\partial_b\gamma_b=\frac12\Delta_z\gamma_b\).
The exact relative square identity is
\[
 \partial_b r_b=I_{v,b}\ge0.                           \tag{VSA11}
\]
There is no factor \(1/2\) on the right: the perspective square
produces the compensating factor two. One may prove it directly by
integrating
\(u_b\Delta n_b-\frac12u_b^2\Delta m_b\).

At \(b=0\), let \(r_0\) denote the Bayes risk for \((Y,V)\), including
singular latent velocity laws. The risks \(r_b\) decrease to \(r_0\)
as \(b\downarrow0\): data processing gives the lower inequality, and
bounded continuous approximations to a bounded optimal \((Y,V)\)
decoder give the upper one. In particular \(0\le q_b\le1/4\), so
\(bq_b\to0\).

Integrating VSA11 on a positive interval and then taking its lower
endpoint to zero gives the exact identity
\[
 \frac1B\int_0^B b I_{v,b}\,db
    =\bar q-q_B.                                      \tag{VSA12}
\]
Here \(q_B=r_X-r_B\) is a noise-scale endpoint, not a new population
called \(B\). In particular the right side is nonnegative.
This keeps the upper boundary and the vanishing lower boundary.
No pointwise bound on \(I_{v,b}\) at \(b=0\) is asserted.

## 4. The actual reset absorbs the velocity Fisher factor

For any \(c>0\), Cauchy--Young gives
\[
 T_b\le \frac b c I_{x,b}+c b I_{v,b}.
\]
Set \(c=a_*/2\), average in \(b\), and combine VSA10 and VSA12.
The resulting same-population inequality is
\[
 \boxed{\quad
 \bar T+\bar S
 \le \frac{2}{a_*B}\int_0^B b I_{x,b}\,db
       -\frac{a_*}{2}(\bar q+q_B)-a_*\bar J .
 \quad}                                                \tag{VSA13}
\]
The damping is an actual part of the original full generator, not
an imposed friction or a reset-rate acceleration.

Every colored Student-convolved output satisfies
\[
 |\nabla_y\log m_{i,b}|\le p/\epsilon.
\]
Consequently the posterior log-odds identity yields
\[
 |\nabla_yu_b|\le \frac{2p}{\epsilon}u_b(1-u_b),
 \qquad
 I_{x,b}\le\frac{p^2}{\epsilon^2}r_b.                  \tag{VSA14}
\]
The zero-color cases follow by continuity. This is the same relative
Student-score mechanism as BBF24, here applied only in raw position.
Using \(b\le B\) in VSA13 gives
\[
 \boxed{\quad
 \bar T+\bar S
 \le \frac{2p^2 B}{a_*\epsilon^2}\bar r
       -\frac{a_*}{2}(\bar q+q_B)-a_*\bar J .
 \quad}                                                \tag{VSA15}
\]
In particular, with
\[
 B=\kappa a_*^2\epsilon^2,\qquad \kappa>0\ \hbox{fixed},
                                                               \tag{VSA16}
\]
the positive clock is \(2p^2\kappa a_*\), independent of
\(\epsilon\), the original contrast, individual row derivatives,
and the actual spatial density. The full law can have arbitrary
principal-order residual jump activity.

This is ONLY the sum of kinetic transport and the marked self-reset
current. The residual physical velocity current is a separate term;
VSA15 does not control the derivative of \(\bar r\) by itself.

## 5. Gaussian position variant and unchanged faces

If the raw position noise is instead Gaussian with covariance \(aI_d\),
the same VSA8--13 hold. Its posterior score gives, for a dimensional
constant,
\[
 I_{x,b}\le \frac{C_d}{a}\,r_b\log(e/r_b).              \tag{VSA17}
\]
For completeness, \(\nabla_yu_b=-a^{-1/2}E[(I-u_b)N_x\mid O]\).
Conditional Cauchy--Schwarz bounds \(aI_{x,b}\) by
\(E[(I-u_b)^2|N_x|^2]\). The multiplier lies in \([0,1]\), has
expectation \(r_b\), and the Gaussian square has an exponential
moment. Splitting its tail, or weighted Jensen, gives VSA17 without
assuming that the multiplier and noise are independent. BBF2 proves
the stronger binary Fisher version of this same Gaussian logarithm.
Concavity then gives
\[
 \bar T+\bar S
 \le C_d\frac{B}{a_*a}\bar r\log(e/\bar r)
       -\frac{a_*}{2}(\bar q+q_B)-a_*\bar J.             \tag{VSA18}
\]
The Student choice VSA15 avoids this logarithmic observation cost.

At a genuine original product birth
\(\mu(dI,dx,dv)=\mu_{I,X}(dI,dx)\eta(v)dv\), one has exactly
\[
 r_b=r_X,\quad q_b=J_b=0\quad\hbox{for every }b\ge0.
                                                               \tag{VSA19}
\]
Thus any established positive raw-position noisy birth face is retained
by the revealed variance average. At every later time, simply using a
position-only predictor gives
\[
 0\le\bar r\le r_X.                                    \tag{VSA20}
\]
The SAME-law noisy spatial classifier fine bound therefore remains
available. This does not claim that its numerical rate improves:
for example the native logarithmic noisy-position rate obtained by
CFL's classifier argument remains logarithmic. If that argument is
used on NLA's law, its fidelity and modulus must be supplied on NLA's
own decoder and fixed-order classical passage; no ground-law transfer
is hidden in VSA20.

At very small \(\epsilon\), VSA19 is not itself a positive uniform
coarse face: the position-only initial bit may already be readable.
A coarse-to-fine argument still has to vary the observation or use
another established coarse face.

## 6. Moving scales and the exact residual obligations

For clarity write \(\bar r(\epsilon,B)=\int_0^1
r(\epsilon,Bz)\,dz\). At fixed physical law,
\[
 \partial_B\bar r=\frac{r(\epsilon,B)-\bar r}{B}
                 =\frac{\bar q-q_B}{B}\ge0.             \tag{VSA21}
\]
This endpoint contribution must be added if \(B\) is changed along
an observation path. It can be compared with the retained terms in
VSA15 only with its actual coefficient \(B'/B\).

The Student scale derivative satisfies
\[
 |\partial_\epsilon k_\epsilon|\le
                         C_{d,p}\epsilon^{-1}k_\epsilon .
\]
The bounded-loss envelope identity, at the current optimal predictor,
therefore gives
\[
 |\partial_\epsilon r_b|
                \le C_{d,p}\epsilon^{-1}r_b,\qquad
 |\partial_\epsilon\bar r|
                \le C_{d,p}\epsilon^{-1}\bar r
                                      \quad(B\ \hbox{fixed}).    \tag{VSA22}
\]
This is a critical logarithmic scale clock when
\(\epsilon\downarrow0\); VSA15 has not erased it.

Finally, collisions leave the raw spatial observed law unchanged.
At a fixed observation the exact physical collision identity is
\[
 (\partial_t r_X)_{\rm collision}=0,\qquad
 (\partial_t r_b)_{\rm collision}
                         =-(\partial_t q_b)_{\rm collision}.
                                                               \tag{VSA23}
\]
The marked reset can be included or separated consistently in this
identity. Merely adding all of \(\bar q\) to \(\bar r\) recovers
\(r_X\); it cancels the velocity collision current AND the useful
self-reset damping. No improvement follows from that relabeling.

A complete use would have to control the remaining SAME-law residual
velocity current by a different signed variance-scale potential, while
retaining the product-birth face, the fine spatial classifier, the
moving-scale terms, and the actual source. This note establishes the
transport/source coupling VSA13--16; it does not supply that further
potential or solve the target.

## 7. Provenance

- RSO26 v1, challenge_self_reset_information_sign_and_kinetic_copy_geometry.md,
  blob 30a26c3672c65b569434d2a4b8c6d0b2179c816a: exact favorable
  independent-product self-source and Gaussian velocity score identity.
- NLA v2, blob a0b78dd9cf86ae5c47327a3028c7754b878fd8e9:
  the actual ordinary law, immutable tag and genuine constant-rate reset.
- BBF v2,
  ../../2026-11-09-signed-current/notes/ballistic_binary_fisher_native_fine_face_and_full_ledger.md,
  blob bb782dd31ae58a21c4fd68c99c57ecc4234668ba, read in full:
  its Gaussian posterior Fisher logarithm and Student relative scores
  are credited; its moving ballistic Fisher ledger is a different
  potential and retains additional Hessian/coefficient/outer terms.
- TFC,
  ../../2026-11-09-signed-current/notes/temporal_gaussian_fisher_commutator_and_fine_face.md,
  blob 6fdd85f463629c88adff51386fee6708c09c94bf, read in full:
  prior temporal Fisher and full-tail scope, not a payment of VSA23.
- CFL, blob 78b977763852b4f062973019e640907d09d831bd,
  Sections 1--4 read in full: the existing same-decoder noisy fine
  rate and its explicit law/limiting-order prerequisites.

The parent asked to test whether actual self-reset damping can absorb
the product-observation transport covariance. The revealed variance
integration VSA12--16 answers that precise part affirmatively. The
ordinary/recent distinction and residual collision warning were
independently emphasized by the parent and the Fourier worker.
