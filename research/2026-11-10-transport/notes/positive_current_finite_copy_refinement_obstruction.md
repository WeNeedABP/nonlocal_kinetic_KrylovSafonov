# Positive selected current is not paid by a finite refinement of the copy

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **PFR**. Status: frozen-prior countertest; independent audit
requested. This is not a native kinetic counterexample.

FPI compares the initial positive current with the risk reduction of a
synthetic all-mark experiment. A possible next step would dominate that
reduction by the risk drop under one fixed finer version of the original
copy. The construction below excludes such a generic linear comparison
for EVERY fixed finite refinement ratio. It also displays the first-order
signed cancellation that a successful native argument must preserve.

## 1. Fixed copy, parameters, and proposed comparison

Work on the circle T=R/(2 pi Z) with normalized Haar measure m. Fix
0<sigma<2 and nu(dw)=|w|^(-1-sigma)dw on R. Let k_t be the wrapped
symmetric stable density whose Fourier multipliers are

\[
\widehat k_t(n)=\exp[-t\kappa_\sigma |n|^\sigma],
\qquad
\kappa_\sigma=\int_{\mathbb R}(1-\cos w)\nu(dw)>0.
\tag{PFR1}
\]

At every fixed t>0 this is a smooth strictly positive density. Fix
a copy age tau>0, a refinement ratio C>1, a learning length h>0,
two coefficients 0<q_0<q_1, and a floor c_0>=0. All remain fixed
while epsilon tends to zero. Put a_t=exp(-kappa_sigma t).

For a common Haar latent Z, a binary measurable function I(Z), and
O_t=Z+Y_t mod 2 pi with independent copy Y_t of density k_t, write

\[
u_t(o)=P(I=1\mid O_t=o),\qquad
R_t=\int u_t(1-u_t)\,dm.
\]

The output population is Haar at both ages. A generic positive-current
scale telescope would need, for example,

\[
\int_{\mathbb T}\int_{\mathbb R}(T_w)_+\,d\nu\,dm
\le K_\tau(R_\tau-R_{\tau/C}),
\tag{PFR2}
\]

with K_tau independent of the common latent tagged prior and bounded
even coefficient. Allowing a factor 1/tau on the right does not change
the question because tau is fixed. The analogous domination of FPI's
finite-learning gain will fail as well.

## 2. Explicit binary microstripes with a low-frequency duty cycle

For 0<epsilon<1/8, let

\[
p_\epsilon(x)=\tfrac12+\epsilon\cos x.
\]

Partition the circle into N equal cells J_k=[x_k,x_k+2pi/N),
x_k=2pi k/N. Define I_(epsilon,N)=1 on the initial subinterval of
J_k of length (2pi/N)p_epsilon(x_k), and zero on the rest of that
cell. For N>=2,

\[
\int I_{\epsilon,N}\,dm
={1\over N}\sum_{k=0}^{N-1}p_\epsilon(x_k)=\tfrac12.
\tag{PFR3}
\]

For every C1 periodic test phi, cellwise subtraction of phi(x_k)
and the Lipschitz bound on p_epsilon give

\[
\left|\int (I_{\epsilon,N}-p_\epsilon)\phi\,dm\right|
\le {C\over N}\bigl(\|\phi'\|_\infty
                         +\epsilon\|\phi\|_\infty\bigr).
\tag{PFR4}
\]

Thus these are actual binary tags, not a fractional-tag replacement;
their weak-* limit at fixed epsilon has the prescribed duty cycle.

Apply PFR4 to all translates of D^j k_t, 0<=j<=2. Smoothness at
the two fixed positive ages gives

\[
\|I_{\epsilon,N}*k_t-(\tfrac12+\epsilon a_t\cos x)\|_{C^2}
\le C_{\tau,C}/N,\qquad t\in\{\tau,\tau/C\}.
\tag{PFR5}
\]

Choose N=N(epsilon) large enough that the right side is at most
epsilon^3. The order is explicit: tau,C are fixed first,
epsilon next, and N last. Let u_t denote the resulting true posterior.
It lies in [1/4,3/4] for sufficiently small epsilon.

## 3. One common bounded increment-even row

Define on this same latent circle

\[
q_{\epsilon,N}(z,w)
=q_0+(q_1-q_0)I_{\epsilon,N}(z).
\tag{PFR6}
\]

The row is independent of w, hence increment-even, and takes values
in the fixed interval [q_0,q_1]. It is one common row for both colors.
Because I is a deterministic function of Z,

\[
\eta_i(o,w)=E[q(Z,w)\mid I=i,O_\tau=o]=q_i
\tag{PFR7}
\]

exactly. There is no reassignment of a source coefficient to a receiver.

At the initial readout let u=u_tau, U=u(1-u), Delta=q_1-q_0, and

\[
\begin{split}
a&=q_0(1-u)+q_1u,\qquad c=U\Delta,\\
d_w&=\tfrac12[u(o+w)+u(o-w)-2u(o)],\\
E_w&=\tfrac12\bigl([u(o+w)-u(o)]^2+
                         [u(o-w)-u(o)]^2\bigr),\\
T_w&=2c\,d_w-(a+c_0)E_w .
\end{split}
\tag{PFR8}
\]

These are exactly CSM/SCE/FPI's paired-current conventions.

## 4. The positive current is of first order in epsilon

Let B={o:cos o<=-3/4} and let W=[pi/2,pi] union [-pi,-pi/2].
Both have strictly positive measure under m and nu respectively.
By PFR5,

\[
d_w=\epsilon a_\tau\cos o(\cos w-1)+O(\epsilon^3).
\]

Consequently d_w>=epsilon a_tau/2 on B x W for small epsilon,
whereas E_w<=C epsilon^2. Also U>=3/16. Thus

\[
T_w\ge c_*\,\epsilon\quad\hbox{on }B\times W,
\tag{PFR9}
\]

where c_*>0 depends only on the fixed parameters.

The integral is finite. In fact PFR5 gives, uniformly in o,

\[
|d_w|\le C\epsilon\min(|w|^2,1),\qquad
E_w\le C\epsilon^2\min(|w|^2,1).
\]

The integral of min(|w|^2,1) against nu is finite for 0<sigma<2.
Writing A_epsilon(o)=int (T_w(o))_+ nu(dw), we obtain

\[
c\epsilon\le\int A_\epsilon\,dm\le C\epsilon,
\qquad 0\le A_\epsilon(o)\le C\epsilon.
\tag{PFR10}
\]

In particular this is not an infinite-count normalization effect.

## 5. Any fixed finite copy refinement gains only second order

The mean tag is exactly 1/2, by PFR3, and PFR5 yields

\[
R_t
=\tfrac14-\tfrac12\epsilon^2a_t^2+O(\epsilon^4),
\qquad t\in\{\tau,\tau/C\}.
\]

Therefore

\[
R_\tau-R_{\tau/C}
=\tfrac12\epsilon^2(a_{\tau/C}^2-a_\tau^2)
                                      +O(\epsilon^4).
\tag{PFR11}
\]

The coefficient is strictly positive for EVERY fixed C>1. Thus
this risk drop is comparable to epsilon^2 while PFR10 is comparable
to epsilon. No fixed constant K_tau can make PFR2 true. The example
does not depend on choosing C close to one or smaller than two.

Now run FPI's frozen two-flag experiment with any M>=2q_1.
Its assumptions hold: the genuine posterior is smooth and bounded
away from 0 and 1, and its selected Hellinger integral is finite.
FPI9, U>=3/16 and PFR10 give

\[
R_\tau-Q_h
\ge\int {hA_\epsilon(o)\over1+hA_\epsilon(o)/U(o)}\,dm(o)
\ge c_h\epsilon .
\tag{PFR12}
\]

Hence its finite-learning risk gain is likewise not bounded by a
fixed multiple of R_tau-R_(tau/C). The frozen experiment observes
coefficient information about microscopic stripes that remain hidden
at both fixed positive copy ages. Its curvature selector has already
been retained in PFR12.

## 6. The complete signed current keeps the missing cancellation

For the exact limiting low mode u_*(o)=1/2+b cos o, b=epsilon a_tau,
the covariance is c_*=(q_1-q_0)(1/4-b^2 cos^2 o), and

\[
\int_{\mathbb T}c_*d_{*,w}\,dm=0,
\]

because both the first and third cosine moments vanish. The negative
square integrates explicitly:

\[
\int_{\mathbb T}T_{*,w}\,dm
=-\left({q_0+q_1\over2}+c_0\right)b^2(1-\cos w).
\tag{PFR13}
\]

For the true binary-stripe posterior, the C2 error in PFR5 controls
the full integrand difference by
C epsilon^3 min(|w|^2,1). After integration,

\[
\int_{\mathbb T}\int_{\mathbb R}T_w\,d\nu\,dm
=-\left({q_0+q_1\over2}+c_0\right)
       \kappa_\sigma a_\tau^2\epsilon^2+O(\epsilon^3)<0
\tag{PFR14}
\]

for small epsilon. Thus the positive and negative parts have
first-order contributions that cancel in the signed current. The
construction excludes a positive-part scale telescope, not a
bound that preserves this cancellation.

## 7. Exact scope and continuation

This example satisfies the common-prior, deterministic-tag,
bounded common increment-even row, actual positive copy, paired
receiver and curvature-selector premises used by the static
comparison. It can also be approximated by continuous bounded rows:
smooth PFR6 at a sufficiently fine scale for each fixed N so that
its L1 error is o(epsilon^3). The positive copy and u in [1/4,3/4]
then make both conditional rates o(epsilon^3)-close to q_i, leaving
PFR10--12 intact.

It does NOT supply the original CPB native field, a small native
transport/curvature budget over a fixed horizon, or an actual kinetic
evolution satisfying all target hypotheses. Its fine-scale stripe
field is precisely not asserted to have those budgets. A torus
statistical diagnostic is also not a counterexample on the target
Euclidean cylinder.

The rigorous conclusion is limited and useful: FPI's auxiliary
initial positive-current control cannot be closed by a generic linear
comparison with one finite refinement of the original copy. A native
argument must use additional physical compatibility, a nonlinear
comparison, or the signed cancellation retained in PFR13--14.

Sources read: FPI 7c211fe701e4b003838b52b2dd9523045e84c94d;
CSM bfd13423a1af65528770783aa64daa8212e48007;
SCE 30d4bf1ccdd13ad233d9881c22319e839360a485.
Written directly through the functioning GitHub connector after the
local runtime outage. No local computation is claimed.
