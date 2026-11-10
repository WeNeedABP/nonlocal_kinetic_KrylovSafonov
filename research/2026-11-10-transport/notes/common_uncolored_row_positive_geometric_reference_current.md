# A common uncolored row gives a positive geometric-reference current

Date: 2026-11-10 UTC. Author: /root/old_prior_current.
Abbreviation: **GDC**.
Status: exact frozen-current diagnostic; independent audit requested.

The parent proposed this test for a concentration-sensitive potential
with reference Q=S alone. The calculation below reconstructs it with
one actual bounded common increment-even row, the genuine TBC copy,
all velocity marks, and the literal reference tangent.

The immutable bit is a fair independent Bernoulli variable. Thus both
color-conditioned rows coincide, the observed posterior is exactly
one half, and the ordinary Brier current is identically zero.
A positive current nevertheless arises from the potential's
uncolored concave density factor. This is a warning about that
additional current, not a native or target counterexample.

## 1. Exact scalar copy and matched frequencies

Work in d=1 and fix 0<sigma<2. Let
\[
 \nu(dw)=|w|^{-1-\sigma}dw,\qquad
 \ell(w)=\langle w\rangle^{-1-\sigma}.
\]
Choose a fixed sufficiently small A_0>0 as specified below.
Let W_tau be exactly the TBC noise, with characteristic multipliers
on the circle T=R/(2pi Z)
\[
 a_k(\tau)=E e^{ikW_\tau}
 =\exp\!\left[-A_0\int_0^\tau ds\int
          (1-\cos(ksw))\ell(w)\nu(dw)\right].
\]
The physical frozen velocity is V=0. Write
\[
 {\cal L}_\tau\phi
   =\frac12\int\delta_{\tau w}^2\phi\,\ell(w)\nu(dw),
 \qquad
 \kappa_\tau(k)=\int(1-\cos(k\tau w))\ell(w)\nu(dw).
 \tag{GDC1}
\]
Thus L_tau cos(kx)=-kappa_tau(k)cos(kx).

For integers n tending to infinity take
\[
 \tau_n=n^{-\sigma/(1+\sigma)}.
\]
Then n tau_n^(1+1/sigma)=1. The scaled TBC characteristic exponent
gives positive limits
\[
 a_n(\tau_n)\longrightarrow A_1
 =e^{-A_0\kappa_\sigma/(1+\sigma)}>0,\qquad
 a_{2n}(\tau_n)\longrightarrow A_2
 =e^{-A_0\kappa_\sigma2^\sigma/(1+\sigma)}>0,
\]
\[
 \kappa_\sigma=\int(1-\cos z)|z|^{-1-\sigma}dz .
 \tag{GDC2}
\]
Also, by changing z=n tau_n w and dominated convergence,
\[
 \tau_n\kappa_{\tau_n}(n)\longrightarrow\kappa_\sigma>0,
 \qquad
 \kappa_\tau(2n)\le4\kappa_\tau(n).                  \tag{GDC3}
\]
The inequality follows from 1-cos(2z)<=4(1-cos z).
No mark cutoff is used in these identities.

## 2. Finite deconvolution realizes the desired common sender

Fix two small amplitudes 0<B<a, to be chosen in that order below.
For each sufficiently large n write tau=tau_n and define the
positive initial spatial density, relative to normalized Haar measure,
\[
 \rho_n(x)=1+\frac{B}{a_n(\tau)}\cos(nx).
 \tag{GDC4}
\]
Choose B small enough that rho_n lies between 3/4 and 5/4.

Put qbar=1+A_0. Define the smooth numerator
\[
 T_n(x)=qbar-\frac{aB}{2}
       +\frac{qbar B-a}{a_n(\tau)}\cos(nx)
       -\frac{aB}{2a_{2n}(\tau)}\cos(2nx),
\]
and the actual common original row
\[
 q_n(x,v,w)=T_n(x)/\rho_n(x).                         \tag{GDC5}
\]
Because the multipliers in GDC2 have fixed positive lower bounds,
first choose a sufficiently small and then B sufficiently small.
The rows q_n then lie, for example, between qbar/2 and 3qbar/2,
uniformly in n. They are smooth in x, independent of v,w, and
increment-even. They do not depend on the immutable bit.

Take A_0 so small that
A_0<(qbar/2)2^(-(1+sigma)/2); this is possible before choosing a,B.
The independent TBC copy is then below the natural global tempered
floor. At the frozen V=0 the natural physical row is exactly
q_n(x)ell(w).

Let the bit I be independent of X~rho_n and V=0, with probabilities
1/2,1/2. Thus it is a genuine immutable binary tag on this frozen law,
and its two copied color densities are exactly P_0=P_1=P/2.
The copied total density is
\[
 P=\rho_n*k_\tau=1+B\cos(nx).
\]
Finite Fourier multiplication in GDC5 gives exactly
\[
 (q_n\rho_n)*k_\tau
       =qbar P-aP\cos(nx).
 \tag{GDC6}
\]
Therefore the complete reverse-physical/forward-copy density tangent is
\[
 \boxed{\quad
 \dot P=-{\cal L}_\tau[(1-a\cos(nx))P].
 \quad}                                             \tag{GDC7}
\]
The A_0 copy term was subtracted from qbar=1+A_0.
Equivalently,
\[
 \dot P=\kappa_\tau(n)(B-a)\cos(nx)
            -\frac{aB}{2}\kappa_\tau(2n)\cos(2nx).
 \tag{GDC8}
\]

This is one exact frozen tangent with all tails.
It is not the derivative of the sequence rho_n as n varies.
Both observed color-conditioned coefficients are equal, and u=1/2
is constant. Accordingly the complete ordinary Brier current is zero:
its conditional coefficient covariance and posterior increments both
vanish.

## 3. A fixed smooth reference and its full tangent

Let K be one fixed even smooth probability convolution kernel on
the circle. It may be the periodization of HSR's heavy Student density.
Write gamma_k=Khat(k). Then |gamma_k|<=1 and gamma_k tends to zero
as |k| tends to infinity. The actual reference and its literal tangent are
\[
 S=K*P=1+B\gamma_n\cos(nx),\qquad
 \dot S=K*\dot P .
 \tag{GDC9}
\]
Fix 0<r<1 and a positive constant H_* (for a binary color potential,
H_*=H(1/2)). Consider the geometric-density functional
\[
 {\cal E}_r=H_*\int P^r S^{1-r}.
 \tag{GDC10}
\]
Its exact derivative is
\[
 \dot{\cal E}_r
 =H_*\int\left[
 r(P/S)^{r-1}\dot P
 +(1-r)(P/S)^r\dot S
 \right].
 \tag{GDC11}
\]
The reference term is present in full. The total masses of dotP
and dotS vanish.

For B small, uniformly in |gamma_n|<=1,
\[
 P/S=1+B(1-\gamma_n)\cos(nx)+O(B^2).
\]
Expand both powers in GDC11 and integrate the first harmonic.
The resulting leading term is
\[
 \boxed{\quad
 \dot{\cal E}_r
 =\frac{H_*r(1-r)}2
       B(a-B)(1-\gamma_n)^2\kappa_\tau(n)
   +O_{r,H_*}\!\left(B^2(a+B)\kappa_\tau(n)\right).
 \quad}                                             \tag{GDC12}
\]
To check the sign explicitly, the P contribution has first-order
coefficient r(r-1)B(1-gamma_n), while the S contribution has
r(1-r)B(1-gamma_n)gamma_n. Their sum is
-r(1-r)B(1-gamma_n)^2. Multiplication by the first-harmonic
tangent kappa_tau(n)(B-a) and the circle average cos^2=1/2
gives the displayed positive term.

The remainder estimate includes the second harmonic in GDC8.
Its coefficient is O(aB kappa_tau(2n)); the bounded power expansions
and GDC3 bound all remainder integrals by the stated order.
The estimate is uniform in n. No sign is assigned to an omitted
quadratic physical term.

Choose a first as in Section 2. Then choose B>0 sufficiently small,
with B<a/2, so the remainder is smaller than one quarter of the
leading positive coefficient once |gamma_n|<=1/2.
It follows that, for all sufficiently large n,
\[
 \dot{\cal E}_r\ge c_{a,B,r,H_*}\kappa_{\tau_n}(n),
 \qquad
 \liminf_{n\to\infty}\tau_n\dot{\cal E}_r>0.
 \tag{GDC13}
\]
The full reference tangent cannot cancel this positive order-1/tau
uncolored production.

The same calculation with S identically one gives gamma_n=0.
Thus even a completely static positive reference has this issue.

## 4. Connection to a regularized Brier-density power

One possible concentration-sensitive potential is
\[
 \Phi_\eta(P_0,P_1,S)
   =S^{1-p}
      \left[
       \frac{(P_0+\eta S/2)(P_1+\eta S/2)}
                     {P+\eta S}
      \right]^p,\qquad 0<p<1.
 \tag{GDC14}
\]
It is jointly concave and homogeneous: the bracket is the concave
Brier perspective of a positive linear augmentation, and
(b,S)->b^p S^(1-p) is concave and coordinatewise increasing.
The balanced augmentation bounds its raw-color derivatives.
Those facts do not give the uncolored physical current a sign.

At the fair posterior P_0=P_1=P/2, the bracket equals
(P+eta S)/4, so
\[
 \Phi_\eta=4^{-p}S^{1-p}(P+\eta S)^p .
\]
For any fixed sufficiently small eta, the tangent is a continuous
perturbation of GDC10 with r=p and H_*=4^(-p); the positive
coefficient persists after reducing eta if needed.
Alternatively take eta to zero first at each fixed n and then
choose a diagonal preserving GDC13. No prescribed joint rate is
claimed here.

Thus making a potential sensitive to density concentration does not,
by itself, remove the current obstruction. It can introduce a positive
UNCOLORED reverse current even when the two color-conditioned rows
are identical. Any viable use of this potential must estimate that
term from additional native dynamics, not from concavity alone.

## 5. Exact scope

The example has one bounded common increment-even original row, a
legal natural transformed row at the frozen phase, an exact TBC copy,
literal identical color-conditioned coefficients, and the full
reference tangent. It is a frozen circle operator diagnostic.

It has no small native phase-bit deficit: the bit is independent and
the posterior is one half. The frozen V=0 prior also has no actual
positive-age PTC velocity concentration. No fixed-horizon CPB field,
true source history, or target counterexample is supplied.
A finite-interval real-line version could be made by the SFR truncation
argument, but no such extension is required or asserted in this note.

This result is complementary to CRD. CRD isolates the survival of a
heterogeneous COLOR current when Q/P tends to the one-sided reference
floor. GDC isolates the extra UNCOLORED current that appears when one
instead uses an independent geometric density reference S.

Exact inspected sources:
- TBC, tempered_ballistic_copy_scores_and_conditional_native_ledger.md,
  f23d3bc7796fb18dc49b423d1a43ad40fd456cfc.
- CRD, concentrated_fixed_reference_power_current_diagnostic.md,
  36c0e1aa2777178d787ba37574583f1f8332a8d8, and independent audit
  7c347b92ea58fe498afccdb174c9accefe501430:
  exact fixed-reference tangent and full-mark scaling conventions.
- BRP, bounded_one_sided_reference_power_potential_and_source_payment.md,
  eac97c5503aef4ae3a4c8e34e9c179c865c9896e:
  the different bounded one-sided potential.
- CMN, research/2026-11-09-signed-current/notes/
  conditional_marginal_tensor_potential_and_fine_face.md,
  7f96b16c3936fb297c9f8263bb946223730e0f36:
  earlier density-weighted potentials and the need to retain their
  complete uncolored/reference derivative.

The authoritative target remains unchanged and unresolved.
