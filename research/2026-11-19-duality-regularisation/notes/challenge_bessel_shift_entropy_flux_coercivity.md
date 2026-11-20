# A correct-carrier shift-entropy budget and variational flux coercivity

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: auxiliary theorem and physical matrix-flux estimate with complete
reconstructed proofs; independent audit requested. The principal Bessel
transport commutator remains. This note does not establish the target
Hölder theorem or a physical occupation estimate.

## 1. The different gradient mismatch

For the fixed Bessel potential `g=J mu`, the variational derivative of an
entropy of g is convolved by J. Consequently the finite matrix flux tests
`J grad log(1+g)`, rather than `grad log(1+g)`. This is a different error
from `grad log(mu/g)`. The latter cannot be changed to the g carrier by
the available relative-Fisher estimate, as proved in
`duality_relative_fisher_carrier_obstruction.md`, blob
`669138f08cfec423d9d9f3421389d2abe2863165` and independently audited in
`../audits/challenge_audit_relative_fisher_carrier.md`.

The present note proves a finite auxiliary budget for the former error
with carrier `1+g`, and hence also with carrier g. It uses the entropy
between translates of an already Bessel-observed density. No comparison
of the original and observed carriers is made.

## 2. Bessel notation and a finite translation-entropy constant

Fix `m>0`. For every c>0, let J_c denote velocity convolution by the
probability kernel

    j_c(w)=integral_0^infinity G_q(w)
               m^c q^(c-1)exp(-mq)/Gamma(c) dq,
    hat(j_c)(eta)=(1+|eta|^2/(2m))^(-c).                    (S1)

Thus `J_c J_e=J_(c+e)`. In the stable application the observed potential
is `J=J_b`, with `0<b=1-sigma/2<1`. We allow an independent c>0 for the
translation kernel; c=b and c=1 will be used below.

Define the equal-mass relative entropy D by its nonnegative generalized
integrand `a log(a/b)-a+b` and put

    C_(d,b,c)=integral j_c(w) D(j_b(.-w)||j_b) dw.            (S2)

This constant is finite, nonnegative, and independent of m. Here is a
direct integrability check. The mixture in (S1) gives, near zero,

    j_e(r) is comparable to r^(2e-d), if 2e<d;
                             1+log(1/r), if 2e=d;
                             1, if 2e>d.                  (S3)

At infinity the same integral, split around q of order r, gives positive
upper and lower bounds of the form an exponential `exp(-sqrt(2m)r)`
times fixed powers of r. In particular `|log j_b(r)|<=C(1+r+|log r|+
|log|log r||)` with the last term needed only near a logarithmic kernel
singularity; all these functions are integrable against both j_b and
j_(b+c). This also follows by retaining a fixed relative-width interval
around the minimizing q for a lower bound and splitting the complementary
q ranges for the upper bound.

Thus Fubini is justified in the identity

    C_(d,b,c)=integral j_b log j_b
                     -integral j_(b+c) log j_b.            (S4)

Both terms on the right are individually finite. Scaling
`j_e^m(w)=m^(d/2)j_e^1(sqrt(m)w)` cancels the common additive logarithm
in (S4), proving independence of m. Formula (S2), rather than a difference
of possibly infinite entropies, is the defining nonnegative expression.

## 3. Data processing for arbitrary priors

Let nu be any finite nonnegative measure on full phase, of mass M. It
need not have a density, a velocity moment, or spatial regularity.
Whenever `z=J_b nu` has a density, convolution data processing gives

    D(z(.-(0,w))||z)<=M D(j_b(.-w)||j_b).                   (S5)

To see this without assumptions on nu, normalize its mass, retain the
latent phase point Y, and compare the joint laws of `(Y,Y+(0,W+w))`
and `(Y,Y+(0,W))`, where W has density j_b. Their relative entropy is
the right side of (S5) divided by M; taking the observed phase marginal
can only decrease it by the integral log-sum inequality. This argument
also applies directly to measures when the x marginal is singular.

After any positive full-phase Gaussian smoothing, both observed measures
have positive densities and (S5) holds literally in density form.
Integrating (S5) against j_c gives a bound by `M C_(d,b,c)`.

## 4. Adding a constant background gives the needed bounded-slope entropy

For a bounded nonnegative integrable density z, write

    j=1+z,      ell=log(1+z),
    V_c(z)=integral (z-J_c z)log(1+z).                     (S6)

The symbol j here is the background density, not the Bessel kernel j_c.
Every integral in (S6) is finite because ell is bounded and z and J_c z
have finite equal mass. Although `1+z` has infinite total mass, its
relative entropy against a translate is well-defined by the nonnegative
generalized integrand. Direct expansion, with the integrable background
differences cancelling, gives

    V_c(z)=integral j_c(w)
             D(1+z(.-(0,w)) || 1+z) dw.                   (S7)

The pointwise log-sum inequality gives

    D(1+a||1+b)<=D(a||b)

for nonnegative finite a,b in the generalized pointwise sense, since an
identical unit background contributes zero relative entropy. Consequently,
if `z=J_b nu` as above,

    0<=V_c(z)<=M C_(d,b,c).                               (S8)

There is no negative ordinary-entropy term in (S6)--(S8), and no moment
condition has been used. The symmetry of j_c also gives the alternative
nonnegative formula

    V_c(z)=(1/2) integral j_c(w) integral
       [z(y+(0,w))-z(y)] [ell(y+(0,w))-ell(y)] dy dw.        (S9)

## 5. Exact dissipation under the separate kinetic Gaussian flow

Let `S_h=G_(Q_p(h))*`, p>=1, with the covariance from
`challenge_physical_auxiliary_bessel_pair_ledger.md`, blob
`2386d17c4a931a736fd75f2d10c7897ff1158a12`, and put

    z_h=J_b S_h mu,   ell_h=log(1+z_h),   B_p=Q_p'/2.

Both `1+z_h` and each of its phase translates solve the same auxiliary
heat equation `partial_h j=div(B_p grad j)`. The two-solution relative
entropy identity applied to (S7) therefore yields

    -partial_h V_c(z_h)
      = integral j_c(w) integral (1+z_h(y))
          |grad ell_h(y+(0,w))-grad ell_h(y)|^2_(B_p) dy dw.
                                                                  (S10)

For completeness, no infinite-background approximation is hidden here.
On a compact positive h interval, z_h and its derivatives are smooth,
z_h is uniformly bounded, its derivatives of each fixed order are L1,
and `integral |grad z_h|^2/z_h` is finite by Gaussian-score Jensen.
Thus the logarithmic ratios in (S7) are bounded, the differentiated terms
are integrable, and integration by parts follows by spatial cutoffs.
The Fisher terms with the background are bounded by a finite multiple
of `integral |grad log(1+z_h)|^2`, uniformly in the translate w, since
`1+z_h<=1+||z_h||_infinity`. Integrating in the probability kernel j_c
is therefore justified on that positive interval. The standard relative
entropy chain rule gives (S10) directly; symmetry/change of variables
puts its carrier in the stated unshifted form.

Let

    E_c(h)=J_c grad ell_h-grad ell_h.

Pointwise Jensen in the same positive matrix B_p, followed by (S10), gives

    integral (1+z_h)|E_c(h)|^2_(B_p)
       <=-partial_h V_c(z_h).                              (S11)

Integrating over positive intervals and using (S8) proves the all-prior
unweighted auxiliary estimate

    integral_0^H integral (1+z_h)|E_c(h)|^2_(B_p) dh
       <=M C_(d,b,c),                for every H>0.         (S12)

The limit at h=0 is taken only in this nonnegative integrated estimate;
an unregularised density or finite ordinary entropy of mu is not assumed.
By the positivity comparison for B_p, (S12) pays both

    integral_0^H h^(p-1) integral (1+z_h)|E_(c,v)|^2 dh,
    integral_0^H h^(p+1) integral (1+z_h)|E_(c,x)|^2 dh.      (S13)

Unlike the forbidden reverse-relative-score replacement, (S12) genuinely
has the needed observed carrier. Its score difference is a convolution
of the observed logarithmic gradient minus that same gradient.

## 6. Coercivity of the legitimate finite matrix flux

Fix a physical time and use the ledger's notation

    z=z_h,   A_h z=S_h(A J_b mu),
    lambda0 I<=A_h<=Lambda0 I,
    eta(z)=(1+z)log(1+z)-z.

The original-mass variational test for `integral eta(z)` is
`S_h^* J_b log(1+z)`. The physical matrix-flux contribution after Gaussian
smoothing is therefore exactly

    F_h=c_m integral A_h z:D_v D_v J_b ell.                (S14)

Put `s_v=grad_v ell` and `E_v=J_b s_v-s_v`. One integration by parts gives

    F_h=-c_m integral (1+z) s_v^T A_h(s_v+E_v)
              -c_m integral z div_v A_h .(s_v+E_v).        (S15)

Here `grad_v z=(1+z)s_v`; this is why the background carrier is useful.
The pointwise bound `|div_v A_h|^2<=d|grad_v A_h|_F^2`, ellipticity, and
two applications of Young's inequality give constants depending only
on `d,lambda0,Lambda0` such that

    F_h<=-(c_m lambda0/2) integral |grad_v z|^2/(1+z)
           +C c_m integral z|grad_v A_h|_F^2
           +C c_m integral (1+z)|E_v|^2.                  (S16)

For example, absorb the `s_v A_h E_v` and `div A_h .s_v` terms with
lambda0/4 of the main Fisher term each, use `z^2/(1+z)<=z`, and bound
the remaining `z div A_h .E_v` by half the sum of its squared factors.
No inverse ratio of original and observed densities occurs in (S16).

The last term in (S16), multiplied by `h^(p-1)` and integrated in h,
is bounded by (S12) with c=b. The middle term with that same weight is
paid by the passive finite-label identity

    -partial_h integral z|A_h|_F^2
       =2 integral z|grad A_h|^2_(B_p),

whose total dissipation is at most `d Lambda0^2 M`. Hence

    integral_0^H h^(p-1) F_h dh
      <=-(c_m lambda0/2) integral_0^H h^(p-1)
                        integral |grad_v z_h|^2/(1+z_h) dh
             +C_(d,b,p,lambda0,Lambda0)c_m M.              (S17)

This estimate is understood first over compact positive auxiliary
intervals, where the physical integrations by parts are justified, and
then by the displayed bounds. For p=1 no auxiliary power is needed.
For p>1 the power is explicit and must not be dropped.

The signed source for this entropy is also harmless: its test
`S_h^*J_b log(1+z_h)` has supremum `O(1+|log h|)` for bounded original
mass, by the Gaussian supremum bound. Thus this particular matrix-flux
repair works with finite-total-variation original sources for all sigma.

## 7. What remains in the physical transport, exactly

The fixed Bessel observation still obeys

    [T,J_b]mu=-(b/m)D_x.D_v P_m z,
    P_m=J_1.

Its entropy contribution is

    R_B=(b/m) integral grad_v P_m z .grad_x ell
       =(b/m) integral (1+z)s_v .P_m s_x.                 (S18)

The second equality uses self-adjointness and commutation with the
velocity derivative. Applying (S12) with c=1 pays the gradient-shift
error `E_(1,x)=P_m s_x-s_x` in its proper auxiliary metric. Accordingly

    R_B=(b/m) integral (1+z)s_v.s_x
              +(b/m) integral (1+z)s_v.E_(1,x).           (S19)

This displays a principal mixed term with coefficient b/m independent
of h. The Gaussian transport commutator contributes

    -h^(p+1) integral (1+z)|s_x|^2
                 +h^p integral (1+z)s_x.s_v.             (S20)

Equations (S19)--(S20) do not form a uniformly negative quadratic form
as h tends to zero. In addition, bounding the error in (S19) by (S13)
requires retaining its powers: the x-shift budget has weight h^(p+1),
while R_B has none. The new shift lemma therefore does not itself pay
the principal Bessel transport or its cross-term scaling.

A complete argument must still exploit physical-time structure, a
different signed correction/trajectory, or another exact cancellation
for (S18). Treating the fixed-m mixed term as a small lower-order error,
or promoting (S17) to a full physical entropy inequality, is not justified.
