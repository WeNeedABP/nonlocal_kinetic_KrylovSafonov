# Conditional Osgood-clock closure and the exact covariance normalization

Date: 2026-11-18 UTC. Author: `/root/receiving_exit`.
Identifier: **OEC28**, version 2.
Status: proved conditional endpoint implication and a normalization
calibration. The required complete native current inequality is UNPROVED.
No target resolution is claimed.

## 1. Same-law bounded coordinates and zero-sink functionals

Use BSH28/SFR28/SAC28's one declared actual common law on a fixed strip
[0,H], its original initial bit, and its true kinetic-box stop. Let

    f_i=a_i/delta,  0<=f_i<=1, f0 f1=0.

The two true receiving coordinates at that stop are zero. For a fixed
integer k>=2, define the actual observed channels

    Q_i^(k)(t,y)=E[1_(t<tau_j) f_i(t,Z_t)^k
                                      g_(Gamma_T(t))(y-Z_t^T)].

All observation kernels use the same prior and actual source law.
At the initial compact cores,
E|f_i^k-1_(I=i)|<=k C_H alpha/delta+o_j(1). For fixed k this tends
to zero when delta=alpha log log(1/alpha).

The following examples have LITERAL zero receiving loss when both
coordinates vanish:

* E=int min(Q0,Q1)dy;
* E=int rho^(1-p) min(Q0,Q1)^p dy, 0<p<=1;
* E=int rho^(1-2p)(Q0 Q1)^p dy, 0<p<=1/2,

where rho is a fixed positive probability density on the observation
space. The statement below applies to any actual functional with the
same proved coarse and fine bounds and bounded total size.

The ACTUAL parent-density perspective
P^(1-2p)Q0^p Q1^p is a different case: for p<1/2 deleting a gray
particle changes P even when its two receiving weights vanish.
Its parent sink must be included in any claimed current. Zero Q_i
receivers alone do not remove that derivative.

## 2. The precise unproved current premise

Fix one structural horizon T>0, and write r=T-t. All constants may
depend on fixed k and the permitted structural parameters, but not
on alpha or the classical index. Suppose that after the fixed-alpha
classical/box limit the actual nonnegative functional E_alpha(t) has

    E_alpha(0)>=c_k>0,       E_alpha(t)<=M_k,

and satisfies, on 0<=t<=T-r_f,

    E_alpha'(t)
       >=-(A_k/r) E_alpha(t)
          -(b_k/r) E_alpha(t) log(C_k/E_alpha(t)),     (OEC1)

with 0<=A_k<infinity, b_k>=0, and C_k>e M_k. Replacing a finite signed
A_k by max(A_k,0) only weakens the premise, so this is without loss.
A distributional version or
an exact integrated version with the corresponding one-sided
derivative is sufficient. Every signed physical, live-label,
covariance and receiving term must already be in OEC1.

In particular, a raw Fisher coefficient 1/(k-1) is NOT itself the
premise. OEC1 requires the FINAL coefficient b_k after substituting
the ACTUAL kinetic covariance and its physical shrinking speed.
A fixed-alpha error o_j(1) may be removed first at that fixed
positive floor. No alpha-uniform classical error rate is assumed.

The useful proposed asymptotic premise is

    b_k ->0 as k->infinity.                            (OEC2)

This is currently unproved for the full native variable-row current.

## 3. Exact scalar comparison

Put V=log(C_k/E). Wherever E>0, OEC1 gives

    V'<=A_k/r+b_k V/r.

For b_k>0,

    V(t)+A_k/b_k
       <=[V(0)+A_k/b_k](T/r)^(b_k).                  (OEC3)

For b_k=0,

    V(t)<=V(0)+A_k log(T/r).                          (OEC4)

These are direct integrating-factor calculations. They remain valid
if E is initially only nonnegative: apply the comparison to E+eta,
using monotonicity of x log(C_k/x) on the relevant bounded interval,
and then let eta decrease to zero at the fixed floor. Thus OEC1
itself prevents a positive initial E from hitting zero before a
positive remaining time.

For each fixed k, the initial lower bound makes V(0) uniformly finite.
Consequently at the fine face,

    log(C_k/E_fine)<=D_k r_f^(-b_k)                   (OEC5)

when b_k>0, with the logarithmic interpretation OEC4 when b_k=0.

## 4. Fine Gaussian cutoffs can beat a sufficiently small final exponent

Write L=log(1/alpha), choose

    delta=alpha log L,
    R_f=L^(-K_f),       r_f=R_f^sigma,
    M=R_f^(-eta),       0<eta<1.                     (OEC6)

For fixed k, the actual Gramian has fixed k-dependent shape constants.
Two latent phases at the same output with standardized Gaussian noise
at most M have kinetic separation at most C_k R_f M. The original
sharp same-time modulus therefore gives their raw-label diameter at
most

    (1+C alpha)(C_k R_f^(1-eta))^alpha+o_j(1).

After the fixed-alpha classical limit this is below 1-2delta whenever

    K_f(1-eta)>2                                      (OEC7)

and alpha is sufficiently small. The lower and upper inside-shifted
hinge supports are then disjoint on the entire good latent set.
Thus one observed coordinate receives mass only from bad Gaussian
noise. Since 0<=f_i^k<=1,

    int min(Q0,Q1)dy<=C exp(-c M^2).

The two fixed-reference power examples in Section 1 obey the
corresponding Holder bound. In all cases, for some fixed theta_k>0,

    E_fine<=D_k exp(-c_k R_f^(-2eta)).                (OEC8)

The fixed power p can be absorbed into c_k. There is no raw overshoot
weight, output-padding baseline, gray sink or opposite-endpoint
debit in OEC8. True box receivers are exactly zero for these
declared functionals.

Comparing OEC5 with OEC8 gives a contradiction as alpha decreases
provided

    sigma b_k<2eta.                                  (OEC9)

For example, choose eta=1/2, K_f=8, and then a fixed k with
b_k<1/sigma. The upper logarithmic growth in OEC5 is at most
D_k L^(8sigma b_k), whereas OEC8 forces it to be at least
c_k L^8-O_k(1). All k-dependent constants are fixed BEFORE alpha
decreases, so they do not affect this strict power comparison.

Thus OEC1 with a final exponent satisfying OEC9, together with the
already proved BSH faces, would close the sharp-failure contradiction.
No horizon averaging is necessary in this additive-error-free
conditional statement. An averaged inequality alone would require
its own comparison argument and is not silently substituted for OEC1.

## 5. The covariance speed can cancel the apparent 1/k gain

Here is the exact scaling issue which a proposed current must check.
In the free kinetic coordinates write L_r w=(r w,w), and use the
Gramian

    Gamma(r)=a int_0^r u^(2/sigma-1) L_u L_u^T du.

Let chi=2+4/sigma and C_M=|S^(d-1)|/[d(2-sigma)].
Then

    L_r^T Gamma(r)^(-1)L_r
          =(chi/a) r^(-2/sigma) I,
    M(A)=int_(w^T A w<=1) ww^T nu(dw)
          =C_M (chi/a)^((sigma-2)/2)
                         r^(2/sigma-1) I.             (OEC10)

If the actual backward covariance coefficient is c_k, so that

    -Gamma_T'(t)=c_k L_r M(A)L_r^T,

the amplitude is determined by

    a^(sigma/2)=c_k C_M chi^((sigma-2)/2).

Therefore the Gaussian leverage has the EXACT dependence

    kappa(r)^sigma=chi/(c_k C_M r).                  (OEC11)

In particular, if c_k is of order 1/k, then kappa^sigma is of order
k/r. A pre-normalization defect

    -(D/k) kappa^sigma E log(C/E)

becomes a final coefficient of order D, not D/k, in OEC1.
More generally, if a positive Fisher reserve c_k is used to cancel
the copy and a logarithmic defect d_k remains, its final clock
depends on d_k/c_k. A small d_k without that ratio is insufficient.

If instead the physical algebra leaves only a NEGATIVE Fisher term
of size 1/k and the backward copy also spends a positive fraction
of order 1/k, both costs must be included before OEC11 is applied.
The copy is not a free operation merely because its coefficient is
small before the covariance amplitude is fixed.

This is a normalization warning, not a proof that every improved
current is impossible. A fixed positive reserve with a vanishing
relative defect, or another genuinely justified covariance mechanism,
could still give OEC2.

## 6. Critical Gaussian copy calibration

The issue is already visible without a native source. For two frozen
Gaussian atoms separated in a velocity direction and with common
variance proportional to c_k^(2/sigma) r^(2/sigma), their Hellinger
overlap has the form

    E(r)=exp[-A_(c_k) r^(-2/sigma)].

Hence V=log(1/E) satisfies exactly

    dV/dt=(2/sigma) V/r.                              (OEC12)

The final logarithmic-clock exponent is 2/sigma, independent of the
small covariance amplitude c_k. Gaussian min-risk has the same
leading exponential behavior, with only logarithmic prefactors.

The fine good-set cutoff requires eta<1, so its logarithmic exponent
2eta/sigma is strictly below this bare-copy critical exponent.
This illustrates why the physical current must supply a real
improvement; slowing the covariance alone cannot establish OEC9.

Sources: BSH28 v1
`7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`; SFR28 v1
`b3463c7ec530b48965e3a94d01c6c2ec6dc478bc`; SAC28 v1
`0a22dbb8a01d3f61706da22733dc219b4af7ee5f`; PKC28 v2
`1a2f08e4b985937f2b112bac7dd6f3323ccc9841` for the Gramian convention.
The Osgood proposal is root's. This note proves its exact conditional
endpoint implication and checks the physical covariance normalization.
Version 2 makes A_k>=0 explicit for the E+eta comparison, following
material_time's independent review. Exact v1 is preserved at
`../versions/receiving_osgood_clock_endpoint_closure_and_covariance_scale_v1.md`,
blob `9a1bbb5221f4a7a03d041e76261a623c1cdc0d1d`.
Fixed authorized deadline: 2026-11-18 04:39:15 UTC.
