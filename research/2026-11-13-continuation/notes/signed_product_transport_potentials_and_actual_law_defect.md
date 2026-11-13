# Signed product transport potentials and the exact actual-law defect

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **SPT**, version 1.
Status: exact auxiliary identities; independent audit requested.
These identities replace no physical population and prove no current closure.

## 1. A genuine finite product population: exact affine identity

Freeze a finite product population, normalized here to mass one:
\(V\) is independent of \((X,I)\), \(I\in[0,1]\),
\[
 E V=E V^3=0,\qquad a:=E V^2>0.
\]
The actual SPC-G product receiver \(\eta_g=r_0g/a_0\) has these properties.
Let independent \(Y\sim\rho\) and Gaussian \(Z\) define
\[
 O=X+\tau Y+\epsilon Z,\qquad D=V-Y.
\]
The positive \(\epsilon\) is FIXED while \(\tau\) varies.
The parent population is frozen; this is the explicit copy-scale derivative,
not the derivative along a physical kinetic evolution.

Set, conditionally on \(O\),
\[
 u=E I,\quad m=E Y,\quad C=\operatorname{Cov}(I,Y),\quad
 B=\operatorname{Var}(Y),\quad A=a+B,\quad b=-C/A.
\]
The exact affine predictor is
\[
 p_1(O,D)=u(O)+b(O)[D+m(O)].
 \tag{SPT1}
\]
Let \({\cal E}_1(\tau)=E(I-p_1)^2\) and
\({\cal T}_1=2E[(I-p_1)D\,\partial_Op_1]\).
Whenever the fixed-degree legality conditions hold,
\[
 \boxed{\quad
 {\cal T}_1={\cal E}_1'
       +2aE\left[{C\over A}\partial_Ou
                       -{C^2\over A^2}\partial_Om\right].
 \quad}                                                     \tag{SPT2}
\]

Here is a direct proof that does not use a parent phase density.
The quadratic envelope and \(O'=Y\) give
\[
 {\cal E}_1'=-2E[(I-p_1)Y\,\partial_Op_1].
\]
Consequently \({\cal T}_1-{\cal E}_1'=2E[(I-p_1)V\partial_Op_1]\).
Write \(R=I-p_1=F-bV\), where
\(F=I-u+b(Y-m)\), and write
\[
 \partial_Op_1=G+b'V,\qquad
 G=u'+b'(m-Y)+bm'.
\]
Condition first on \((X,I,Y,Z,O)\) and use the fixed first three moments
of \(V\). The average of \(RV\partial_Op_1\) is
\(a(Fb'-bG)\). Next condition on \(O\):
\(E[F\mid O]=0\) and \(E[G\mid O]=u'+bm'\).
Thus the result is \(-ab(u'+bm')\), exactly SPT2.

For the fixed artificial receiver \(\rho=c e^{-\langle y\rangle}\),
the residual signed term in SPT2 is retained. Its bounded score gives
the identities
\[
 u'=\operatorname{Cov}(I,S^\rho\mid O),\qquad
 m'=\tau^{-1}+\operatorname{Cov}(Y,S^\rho\mid O),\qquad
 S^\rho=\tau^{-1}(\log\rho)'(Y).
 \tag{SPT3}
\]
They follow by differentiating the \(Y\) convolution, including the
explicit derivative of \(Y\) in the second identity.
No sign for the remainder in SPT2 is asserted for this receiver.

## 2. A useful signed Gaussian-receiver calibration

If the ARTIFICIAL receiver is instead \(Y\sim N(0,b_0)\), the ACTUAL
product \(V\) need not be Gaussian. Then
\(S^\rho=-Y/(\tau b_0)\), so
\[
 u'=-C/(\tau b_0),\qquad
 m'=\tau^{-1}-B/(\tau b_0).
\]
Substitution into SPT2 gives the exact favorable identity
\[
 \boxed{\quad
 {\cal T}_1={\cal E}_1'
 -{2a\over\tau}\left(1+{a\over b_0}\right)
                  E\left[{C^2\over A^2}\right]
 \le {\cal E}_1'.\quad}                                  \tag{SPT4}
\]
This is an integrated product-source potential, not a pointwise
energy bound of the kind refuted by SRF/SRE.

At this fixed degree its legality does not require a bounded Gaussian
logarithmic gradient. The score is linear in \(Y\); finite higher
moments, the strictly positive variance \(A\ge a\), and the Gaussian
copy justify the displayed affine calculations by cutoffs.
For compact \(X\), all required moments and global cutoff passages
are immediate from the fixed \(V,Y,Z\) moments. This statement does
not silently extend SPC-G's all-degree bounded-score proof to an
unbounded-score receiver; such an all-degree extension would require
its own estimates.

## 3. Exact pulse potential in the Fourier calibration

The following paragraph describes the translation-invariant
per-unit-length Fourier calculation. It is a DIAGNOSTIC algebraic
model; it is not substituted for a finite prior.
SRF gives its rigorous fixed compact-source high-frequency realization.

Let \(E[I\mid X]=1/2+\zeta\cos(kX)\), \(0<\zeta<1/4\), let \(V,Y\)
be symmetric and independent, and average over the spatial phase.
Write
\[
 y_2=E Y^2,\qquad M_2=E V^2+y_2,\qquad
 \phi(t)=E e^{-itY},\qquad t=k\tau.
\]
The exact degree-one transport is
\[
 {\cal T}_1=-{\zeta^2 k\over M_2}
                   \phi'(t)[\phi''(t)+y_2\phi(t)].
\]
Therefore
\[
 {\cal T}_1=-{d\over d\tau}{\cal P}_1(k\tau),\qquad
 {\cal P}_1(t)={\zeta^2\over2M_2}
                     [\phi'(t)^2+y_2\phi(t)^2]\ge0.
 \tag{SPT5}
\]
For the ACTUAL artificial receiver \(\rho=c e^{-\sqrt{1+y^2}}\),
SRF proves that every fixed derivative of \(\phi\) is
\(O(e^{-t}(1+t)^{-3/2})\). Hence
\[
 {\cal P}_1(t)\le C e^{-2t}(1+t)^{-3},\qquad
 \int_0^\infty{\cal T}_1\,d\tau
                   ={\zeta^2 y_2\over2M_2}.
 \tag{SPT6}
\]
The integral is independent of the spatial frequency \(k\).

In this receiver case the current is also nonnegative at every \(t\ge0\).
The subordination formula in SRF expresses \(\rho\) as a positive mixture
of centered Gaussian densities. Thus, for a positive variance variable \(B_0\),
\[
 \phi(t)=E e^{-B_0t^2/2},\qquad E B_0=y_2.
\]
We have \(\phi'\le0\) and
\[
 \phi''+y_2\phi
 =t^2E[B_0^2e^{-B_0t^2/2}]
       +E B_0\,E e^{-B_0t^2/2}
       -E[B_0e^{-B_0t^2/2}]\ge0.
\]
The last two terms are nonnegative because an increasing variable and
a decreasing function have nonpositive covariance.
Consequently the integral of the absolute current in SPT6 is the same
finite value. In particular, the SRE pointwise explosion at large
frequency is a narrow pulse, and its high-\(t\) integrated tail tends
to zero. It cannot by itself refute an integrated signed estimate.

## 4. Every finite Fourier degree has a quadratic boundary primitive

Still in the explicitly limited translation-invariant diagnostic, let
\(P_n\) be real orthonormal polynomials for the fixed symmetric law
of \(D=V-Y\), with positive leading coefficient. Define
\[
 c_n(t)=E[e^{-itY}P_n(V-Y)].
\]
Let \(\alpha_{n+1}>0\) be the raising coefficient in
\[
 dP_n(d)=\alpha_{n+1}P_{n+1}(d)+\alpha_nP_{n-1}(d).
\]
The exact transport after spatial-phase averaging is
\[
 {\cal T}_N=\zeta^2 k\alpha_{N+1}
                   \operatorname{Im}(c_{N+1}\overline{c_N}).
 \tag{SPT7}
\]
Indeed only the degree \(N+1\) residual component survives multiplication
of the degree-\(N\) predictor by \(D\); averaging two real Fourier
waves supplies the usual factor \(1/2\), cancelled by the factor 2
in the transport.

Symmetry implies that \(c_n=i^n C_n\), where \(C_n\) is a REAL linear
combination of \(\phi^{(j)}\) with \(j\le n\) and \(j\equiv n\pmod2\).
This can also be read directly from
\[
 c_n(t)=E_V P_n(V-i\partial_t)\phi(t).
\]
Thus the right side of SPT7, divided by \(k\), is a finite quadratic
differential polynomial in \(\phi\) in which every monomial has odd
total derivative order. Each such monomial is an exact derivative.
For \(l-j=2m+1\ge1\),
\[
 \phi^{(j)}\phi^{(l)}
 ={d\over dt}\left[
 \sum_{r=0}^{m-1}(-1)^r\phi^{(j+r)}\phi^{(l-1-r)}
       +{(-1)^m\over2}\big(\phi^{(j+m)}\big)^2\right].
 \tag{SPT8}
\]
The empty sum is zero. Interchanging \(j,l\) handles the other ordering.

It follows that there is an explicit quadratic expression
\({\cal P}_N(\phi,\ldots,\phi^{(N)})\), chosen to vanish at infinity,
such that
\[
 {\cal T}_N=-{d\over d\tau}{\cal P}_N(k\tau).
 \tag{SPT9}
\]
For the actual exponential receiver,
\[
 |{\cal P}_N(t)|\le C_N e^{-2t}(1+t)^{-3}
\]
at each FIXED degree. No sign and no bound uniform in \(N\) is
claimed for these general primitives. Neither moment determinacy
nor polynomial graph closure is assumed.

For orientation only, if BOTH \(V\sim N(0,a)\) and \(Y\sim N(0,b)\),
the Hermite calculation gives
\[
 {\cal T}_N=\zeta^2 k\,b t\,e^{-bt^2}
                 {(b^2t^2/(a+b))^N\over N!},
\]
\[
 {\cal P}_N(t)
 ={\zeta^2\over2}\left({b\over a+b}\right)^N
               e^{-bt^2}\sum_{j=0}^N{(bt^2)^j\over j!}.
 \tag{SPT10}
\]
This is nonnegative and bounded by
\(\zeta^2[b/(a+b)]^N/2\), so the signed integral tends to zero
geometrically with degree. The actual SPC-G parent is not Gaussian
after general kinetic continuation; SPT10 is not imported there.

## 5. The precise defect for an actual continued population

For an arbitrary actual phase population with the same independent copy,
let
\[
 u=E[I\mid O],\quad d=E[D\mid O],\quad
 p_1=u+b(D-d),\quad R=I-p_1 .
\]
Define the actual conditional residual moments
\[
 H_V=E[RV\mid O],\qquad
 K_V=E[RV(D-d)\mid O].
\]
Freeze this actual population while taking the explicit copy derivative.
The same envelope argument now gives EXACTLY
\[
 {\cal T}_1-\partial_\tau^{copy}{\cal E}_1
   =2E\left[(u'-bd')H_V+b'K_V\right].
 \tag{SPT11}
\]
At the literal symmetric product source,
\(H_V=-ab,\ K_V=0,\ d=-m\), so SPT11 reduces to SPT2.
After full kinetic continuation, neither replacement is automatic.

Equation SPT11 is the exact extension obligation: the conditional
mixed residual \(K_V\), the failure of \(H_V=-ab\), and their pairing
with the actual output derivatives must be retained.
Along a varying physical law there are additionally its actual
generator/source contributions to \(d{\cal E}_1/d\tau\).
The symbol \(\partial_\tau^{copy}\) must not be replaced by that total
derivative without inserting those contributions.

The pointwise SRF/SRE results show why an unconditional instantaneous
replacement by adjacent gains and the retained physical forms cannot
supply this payment. A signed spacetime identity, source chronology,
or a native-specific error estimate could still do so; none has
been established here.

## 6. A separate algebraic observation about regression spaces

If a finite-dimensional regression space consists of GLOBAL polynomials
in BOTH output \(O\) and difference \(D\), of total degree at most \(N\),
then \(D\partial_Op_N\) belongs to that same space. The corresponding
transport vanishes exactly by the global normal equations:
\[
 E[(I-p_N)D\partial_Op_N]=0.                            \tag{SPT12}
\]
SPC's pointwise physical inequality still applies, with \(O\) frozen,
to each such polynomial.

This observation is not a global construction. The actual weighted
kinetic population has not been proved to have all spatial moments.
Stopping \(X\) to obtain them introduces an actual reverse exit loss
of an unbounded predictor, and a spatial weight introduces its true
transport reaction. Moreover, polynomial approximation of the fine
spatial decoder needs its own density argument. SPT12 does not
authorize dropping any of those terms.

Exact sources:
- SRF v1: d9a172b0039fb3331317d1c42e23cd515c8590b3.
- SRE v1: dfef93bcf92f7fdf13191cb8f82e43495252377b.
- SPC v1: 1e1b06e24fc87de902e1325ee228a517ba72051d.
- SPC-G v1: e489322fab3867442e0928e481de3d1d6f650e41.
- RGT v1: ce5264a2e26769d4514cd6e10f24a6d9eeaa38ff.

Provenance: /root requested the signed spacetime/potential test after
the pointwise counterexamples. The identities above preserve the
finite-source scope, distinguish frozen-copy and physical derivatives,
and isolate the actual continued-law defect.
