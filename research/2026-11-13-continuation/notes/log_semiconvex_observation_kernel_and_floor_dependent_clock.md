# A log-semiconvex observation kernel gives an explicit floor-dependent clock

Date: 2026-11-13 UTC. Author: /root/native_communication.
Abbreviation: **PRC-G**, version 2.
Status: proved auxiliary current bound; independent audit requested.
The clock is NOT uniform as the Gaussian floor vanishes.

This complements PRC-L's legality theorem with a simple all-mark
upper bound for the unrestricted current. It also calibrates why
PRC-C requires a structural risk clock, while allowing floor-dependent
constants only in vanishing native errors.

## 1. A pointwise full-generator lower bound

Fix an output o=(f,d), a parent spatial point x, tau in [0,H],
and epsilon>0. Use the unweighted observation kernel
\[
 K(v)=g(v)\rho(v-d)\varphi_\epsilon(f-x-\tau v),
\]
where g=exp(-<v>^beta), 0<beta<1, and rho is the JBP/PCL density.
The stated bounded first and second relative derivatives of rho
give a uniform lower bound for Hess log rho. The same is true
for log g. The Gaussian term has exact Hessian
-(tau^2/epsilon^2)Id. Consequently
\[
 D_v^2\log K(v)\ge-A_{\tau,\epsilon}Id,\qquad
 A_{\tau,\epsilon}=C_0+\tau^2/\epsilon^2,
 \tag{PCG1}
\]
uniformly in x,v,f,d and in the original parent measure.

Global log-semiconvexity implies, for EVERY w,
\[
 \log K(v\pm w)\ge\log K(v)
       \pm\nabla\log K(v)\cdot w-\tfrac12A_{\tau,\epsilon}|w|^2.
\]
Add the two exponentials and use cosh>=1:
\[
 K(v+w)+K(v-w)
   \ge2K(v)e^{-A_{\tau,\epsilon}|w|^2/2}.
 \tag{PCG2}
\]
In particular
\[
 \delta_w^2K(v)
 \ge-2K(v)[1-e^{-A_{\tau,\epsilon}|w|^2/2}].
\]

For ANY bounded original increment-even row 0<=q<=Lambda_0,
its full stable generator therefore satisfies
\[
 \begin{split}
 L_qK(v)
 &={1\over2}\int q(v,w)\delta_w^2K(v)\nu(dw)\\
 &\ge-\Lambda_0 K(v)
       \int[1-e^{-A_{\tau,\epsilon}|w|^2/2}]\nu(dw)\\
 &=-C_{n,\sigma}\Lambda_0 A_{\tau,\epsilon}^{\sigma/2}K(v).
 \end{split}                                             \tag{PCG3}
\]
The final equality is radial rescaling. Its integral is finite:
the numerator is quadratic near zero and bounded at infinity.
Thus every physical mark is included. No Gaussian shift likelihood
is integrated over a stable tail.

Write
\[
 k_\epsilon(\tau)
 =C[1+(\tau/\epsilon)^\sigma].
 \tag{PCG4}
\]
Then PCG3 is L_qK>=-k_epsilon(tau)K. No lower ellipticity,
coefficient derivative, or parent density is needed for this bound.
The original evenness is essential to the paired argument.

## 2. Consequence for the unrestricted frozen binary current

Let p_i=h(f)int K(v)M_i(dx,dv) be the same current output densities,
and define their physical derivative contributions
\[
 A_i(o)=h(f)\int L_qK(v)\,M_i(dx,dv).
\]
The fixed positive multiplier h(f) is outside the velocity generator
because the output o is held fixed in this density calculation.
PCG3 yields
\[
 A_i(o)\ge-k_\epsilon(\tau)p_i(o),\qquad i=0,1.
 \tag{PCG5}
\]

For the unrestricted posterior u=p_1/(p_0+p_1), PRC-L identifies
the reverse frozen current as
\[
 J=-\int[u(o)^2 A_0(o)+(1-u(o))^2A_1(o)]\,do.
\]
All coefficients of A_i in this expression are nonnegative.
Consequently
\[
 \boxed{\quad
 J(T,\tau)\le k_\epsilon(\tau)R(T,\tau).
 \quad}                                                   \tag{PCG6}
\]
This holds for the complete current of the actual prior, including
all large receivers. It is not a bound obtained by dropping an
infinite natural outgoing rate.

Along the actual source population, the same estimate reads
\[
 \partial_t p_i+k_\epsilon(T-t)p_i\ge p_i^{\rm source}
\]
in the L1/distributional sense of PRC-L. Thus it also provides
a one-sided lower bound for each BLURRED colored output density
along its fixed-T characteristic. It is not an unblurred endpoint
minorization or a comparison between different physical rows.

## 3. Exact cost of this clock in the source-to-fine argument

An integrating factor for PCG6 is
\[
 w_\epsilon(\tau)
 =\exp\!\left[-C\tau
       -{C\tau^{1+\sigma}\over(1+\sigma)\epsilon^\sigma}\right].
 \tag{PCG7}
\]
The zero initial population and literal positive birth source give
the same lower-risk calculation as PRC-C, but the surviving source
floor is now at best the one certified by
\[
 e^{-CH-C H^{1+\sigma}/((1+\sigma)\epsilon^\sigma)}
        c_{\rm src}.
 \tag{PCG8}
\]
This is positive at each fixed epsilon, as it must be. It deteriorates
rapidly as the observation resolves finer scales.

For a logarithmic range up to M, the native fine classifier requires
epsilon<=e^{-M}. Even taking the largest permitted epsilon, the
lower bound certified by PCG8 has order
\[
 c_{\rm src}\exp[-C-Ce^{\sigma M}].
\]
Multiplying it by a range of length M does not contradict the
constant fine budget. Hence PCG6 by itself does not satisfy PRC-C's
structural-clock hypothesis.

The distinction is precise: C_epsilon times vanishing native work
can be removed at each fixed floor before increasing M; the same
C_epsilon multiplying the risk weakens the positive source floor
and survives that limit.

The Gaussian width has remained FIXED along every characteristic.
Setting epsilon comparable to tau would reduce the displayed
physical clock, but it changes the observation itself. Differentiating
that varying Gaussian adds a separate noise-evolution current.
No sign or payment for that new term is proved here, and JBP's
fixed-noise transport cancellation cannot simply be reused.

## 4. Scope

PRC-G is a genuine prior-independent all-mark bound at a fixed
Gaussian floor. It needs neither a polynomial predictor nor
conditional independence of the row and color. Its proof uses
only the original even row and a log-semiconvex observation kernel.

It does not pay PRC's signed covariance with the structural clock
needed for the target, establish a uniform spatial communication
theorem, or prove a posterior time-Lp bound. The original target
remains unresolved.

Exact sources:
- PRC-L v2: 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049.
- PRC v1: bcc24c5be9d723a0ef1df376fb913221e30739fc.
- JBP v1: 8435117a14ed78899841d99957ccb64c3d01d5e1.
- PRC-C v1: d9abebd4ad91abb312fcdf3819f3826178b905ae.
