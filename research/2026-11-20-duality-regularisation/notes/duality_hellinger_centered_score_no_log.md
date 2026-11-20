# Centered posterior scores remove the logarithm from the matrix residual

Date: 20 November 2026. Author: `/root/duality_bridge`.

Status: new auxiliary Gaussian identity and a strengthened actual
power-height local action. Section V6 gives the stronger signed version,
independently suggested by `/root` after reading V1--5. Independent reconstruction requested. This
removes a logarithm from ONE history; it does not make that history a
strict fraction of coarse communication or remove the incoming heat.

## V1. Prior checks and exact difference

Read completely:

- MHD27, `research/2026-11-17-morning-continuation/notes/joint_current_matrix_hellinger_covariance_divergence.md`,
  blob `c2e0d07b80642e25a6ac6931f9572e9bb28002da`;
- BCV27, `research/2026-11-17-morning-continuation/notes/alternative_centered_coefficient_bit_and_semiconvex_score_identity.md`,
  blob `26a80737e803e717c29fc3b48f445d21c3d0dee7`;
- AHD27 v2, `research/2026-11-17-morning-continuation/notes/alternative_asymmetric_hellinger_matrix_clock_and_exponent_interval.md`,
  blob `46497bb9279be318137479e524c126ba9cdb49a1`;
- current power-height Hellinger action, exact preserved source
  `versions/challenge_hellinger_power_height_source_action_e4c6b27.md`,
  blob `e4c6b27eb6437c15eac3222a37ea1e15f36af68d` (HH), especially
  HH10--14.

MHD7 already proves the geometric-density common-score bound without a
logarithm. MHD then pays the coefficient derivative by a covariance
potential, leaving its orientation/boundary problem. The elementary
posterior-VARIANCE sum below pays the coefficient derivative directly
on the SAME Hellinger carrier. Neither a covariance-amplitude derivative
nor operational differentiation of a rough coefficient is used.

## V2. Fixed common Gaussian observation

Let two finite positive latent measures mu_i be observed through the
same independent Gaussian with ACTUAL covariance 2C, C>0. The latent
variables include all original current/row/history labels. Write

    n_i(y)=int gamma_(2C)(y-Z)dmu_i,
    e(y)=sqrt(n0 n1), E=int e,
    D=L^T grad_y,
    Xi=-(1/2)L^T C^(-1)(y-Z),
    Kappa=L^T(2C)^(-1)L,
    s_i=D log n_i=E_i[Xi|y],
    g=D log e=(s0+s1)/2,
    V_i(y)=Cov_i(Xi|y).                              (V1)

A zero colour is handled by a limit. The exact Gaussian posterior
Hessian identity is

    V_i=D^2 log n_i+Kappa.                            (V2)

Here D^2 is the matrix of the fixed commuting physical directions.
Consequently the two posterior variances satisfy pointwise

    V_0+V_1=2D^2 log e+2Kappa.                        (V3)

Integrating against e and integrating by parts gives the EXACT budget

    int e tr(V_0+V_1)
          =2 tr(Kappa)E-2int e|g|^2.                 (V4)

In particular both terms on the right are nonnegative after rearranging,
and

    0<=G:=int e|g|^2<=K:=tr(Kappa)E,
    int e tr(V_0+V_1)=2(K-G).                        (V5)

The original priors require no phase moments. At a positive Gaussian
floor, MHD9's mixed Gaussian moment bound supplies finite integrated
first/second derivatives and the cutoff passage; MHD7 supplies Fisher
finiteness. One may alternatively prove V2--4 for compact latent priors,
use those Gaussian moment bounds on every positive floor, and pass the
compact truncation. The conditional variances are nonnegative, so no
uncontrolled cancellation of two infinite positive parts occurs.

The centering in V_i is essential. The RAW second moments instead sum
to `2K+(1/2)int e|s1-s0|^2` after integration, and their relative-score part
can indeed require the familiar risk-log upper bound.

## V3. Bounded matrix labels on the exact overlap carrier

Let the same latent priors carry symmetric matrices in the ORIGINAL
interval

    lambda_* I<=A_lat<=Lambda_* I,
    A_i=E_i[A_lat|y],    Delta_L=Lambda_*-lambda_*.

The derivative of a posterior label is its centered covariance. In
particular the vector divergence is

    div_D A_i=E_i[(A_lat-A_i)(Xi-s_i)|y].              (V6)

Both A_lat and A_i lie in the stated interval, so
`||A_lat-A_i||_op<=Delta_L`. Conditional Cauchy--Schwarz gives

    |div_D A_i|^2<=Delta_L^2 tr V_i.                  (V7)

No state derivative of A_lat is taken. Thus

    ||div_D(A1-A0)||_(L2(e))
        <=Delta_L sqrt[2 int e tr(V0+V1)]
        =2Delta_L sqrt(K-G).                         (V8)

The other part of HH11's residual is bounded by

    ||(A1-A0)g||_(L2(e))<=Delta_L sqrt G.

For the COMPLETE actual residual

    R=div_D(A1-A0)+(A1-A0)g,

Minkowski and Cauchy--Schwarz now give

    int e|R|^2
       <=Delta_L^2[2sqrt(K-G)+sqrt G]^2
       <=5 Delta_L^2 tr(Kappa) E.                   (V9)

This has NO logarithm, no covariance-potential endpoint, and no source
capacity. It also vanishes at zero coefficient contrast. The matrix
label may depend on the original latent colour/history; common Gaussian
noise and the structural matrix interval are the needed hypotheses.

For completeness, the uncontracted coefficient gradient obeys a similar
bound with the appropriate finite matrix dimension factor, by applying
centered covariance to each entry. V9 uses the sharper operator-norm
bound on the contracted divergence and needs no such factor.

## V4. Strengthened source-compatible actual bridge action

Keep the exact arithmetic-height bridge and source notation of HH9--12:
F(u)=u^(-p), p>0, original mark Q, conditional matrices A_i, and

    I=int e|s1-s0|^2/4,
    S=sum_i int T_i B_i,
    eta_p=1/[2(p+1)].

The actual KW/germ proof supplies the SAME positive source S and the
sharp original-matrix current/source relation. HH12 is

    d_s E>= [Q/(8(2p+1))]
                    int e Delta^T Abar Delta ds
               +(Q/8)int e R dot Delta ds+eta_p dS,
    Abar=(A0+A1)/2, Delta=s1-s0.                     (V10)

Apply Young to the R term with
`a=lambda_*/[2(2p+1)]` in `R dot Delta>=-a|Delta|^2-|R|^2/(4a)`.
Using V9 yields

    d_s E>= [lambda_* Q/(4(2p+1))] I ds+eta_p dS
       -[5(2p+1)Delta_L^2/(16lambda_*)]
                                      Q tr(Kappa_s)E ds. (V11)

If the actual Gaussian heat matrix decreases at rate -bQ LL^T,
its exact antiheat contribution is -bQ I. Hence for
`b<=lambda_*/[8(2p+1)]`,

    d_s E>= [lambda_* Q/(8(2p+1))] I ds+eta_p dS
       -[5(2p+1)Delta_L^2/(16lambda_*)]
                                      Q tr(Kappa_s)E ds. (V12)

All measures, posteriors, marks and actual source weights are unchanged.
The independent Gaussian sample is not in the height filtration, which
is exactly what permits V2. Singular/germ source uses the same exact
positive entropy secants as HH14; V12 is a measure inequality.

Using `tr(Kappa_s)<=d kappa_s` gives the scalar-score convention of the
existing rectangle with explicit constant
`5d(2p+1)Delta_L^2/(16lambda_*)`. There is no hidden original coefficient
regularity assumption or small-contrast hypothesis.

## V5. Exact effect on the rectangle and remaining obligation

The finite-cap Hellinger rectangle HC12, exact source
`5352fbe7d36674c77cd31754d1a9e06c1c580301`, can replace its ACTUAL
risk-log history by the linear-overlap history

    H_act,lin^psi=E sum_j psi(t_j) int_epsilon^R int_0^1
                           Q_j tr(Kappa_(j,s,r))E(j,s,r)dsdr. (V13)

The coefficient in V12 multiplies it. The frozen-INCOMING heat debit
still uses its true risk-log history: Gaussian heat Fisher of a pair
of far-apart point priors can be much larger than leverage times overlap,
so V4 must not be misread as a bound for that relative Fisher. Root's
incoming-heat theorem and its original coefficient b remain necessary.

The actual receiver classifier now gives a p>2 summable native upper
certificate without its logarithm:

    C [int psi dt]/b int_z0^infinity
                     [(1+tau z)^(-p/2)+exp(-d z)]dz. (V14)

The same capped scalar passage applies; its added actual-history floor
is only O(sqrt(d_M)), while the old heat history keeps its risk-log cap
floor. This is a genuine stronger numerical estimate, but it still has
the same noise power and does not establish a strict same-coarse
comparison. Further use of the positive Fisher/source or of native
joint geometry remains required.


## V6. Stronger signed Hessian payment: no Fisher or curvature loss

After reading the first version, `/root` proposed keeping the full
signed residual instead of applying Young to its L2 bound. The author
and `/root/native_challenge` independently reconstructed the following
identity. It is stronger than V9--12 and is the preferred application.
The exact first version is preserved in
`versions/duality_hellinger_centered_score_no_log_1b40841.md`, blob
`1b4084199ba2fc544931a88d63408759d833e6ad`.

Put B=A1-A0 and d=s1-s0. Since eR=div_D(eB), integration by parts gives

    int e R dot d = -int e B:Dd
                   = -int e B:(V1-V0).               (V15)

The second identity is V2: the two common Gaussian leverage matrices
cancel in Dd. Since V_i are positive semidefinite and ||B||<=Delta_L,

    |int e R dot d|
       <=Delta_L int e tr(V0+V1)
       =2Delta_L[tr(Kappa)E-G]
       <=2Delta_L tr(Kappa)E.                        (V16)

For the spatial cutoff in the first integration, its boundary remainder
is bounded by `C/R_cut sqrt(E int e|d|^2)`, using bounded B. HH7 gives
the required finite relative Fisher at every positive covariance floor.
The second integration uses V4. Thus the assertion holds for arbitrary
finite latent priors with the same Gaussian observation, without phase
moments. No covariance-space divergence is substituted for physical
age differentiation.

Insert V16 DIRECTLY into HH12, before any Young inequality. The full
source-completed relative Fisher remains:

    d_s E >= [Q/(8(2p+1))]
                    int e d^T Abar d ds + eta_p dS
              -(Q Delta_L/4)[tr(Kappa_s)E-G_s]ds.   (V17)

The optional favorable common-score term `Q Delta_L G_s/4` can be kept.
For a mirror covariance derivative -bQ LL^T, add exactly -bQ I ds.
In particular, if b<=lambda_*/[4(2p+1)], then

    d_s E >= [lambda_* Q/(4(2p+1))]I ds+eta_p dS
                    -(Q Delta_L/4)tr(Kappa_s)E ds.  (V18)

The coefficient error is now LINEAR in contrast and INDEPENDENT of p;
no Fisher is lost to its payment. The threshold in V18 is separate
from the actual incoming-dilation restriction needed for the entrance
heat theorem. The actual source/germ/positive-secant conventions remain
unchanged.

## V7. General logconvex height features retain their full weighted Fisher

The stronger identity also applies to the variable-margin construction
`challenge_logconvex_exponential_power_height.md`, frozen source
`32fc3367ce0557bbefd6806d04fc8d1f9f1547fe`. Its LX8 defines the actual
conditional weighted matrix Abar^chi, weighted Fisher
`I_chi=(1/4)int e d^T Abar^chi d`, and genuine retained source S_chi.
Substitution of V16 into LX8 gives directly

    d_s E >=(Q/2)I_chi ds+dS_chi
              -(Q Delta_L/4)[tr(Kappa_s)E-G_s]ds.   (V19)

There is NO inverse weighted matrix in this estimate. Thus the earlier
log-cubic bound from LX13--15 is valid but unnecessary for this signed
coefficient work. After adding the mirror covariance decrement, the
exact remaining adverse term is -bQ I ds. It may be handled by LX17's
level comparison where its stated entropy-range condition holds, or
by the Gaussian relative-Fisher estimate

    bQ I<=C_d bQ kappa E log(eM_raw/E).               (V20)

Consequently this variable-margin action requires a LINEAR coefficient
history plus a b-weighted risk-log antiheat history. Its entrance still
has its original separately weighted frozen-pre heat debit. No history
is silently identified with another one, and no fixed b is asserted to
satisfy the level-absorption condition at arbitrarily small E.

For a pure exponential height feature the logarithmic curvature margin
is zero. The same exact source square completion then leaves no relative
Fisher or retained continuous source, but V16 still pays the coefficient
work linearly. This is a valid critical limiting action, not a coercive
hypoelliptic theorem: its mirror antiheat and complete faces remain.

The sharper residual in V15 may be useful beyond its absolute estimate:
it depends on the DIFFERENCE of two centered posterior covariance
matrices. Dropping that distinction or the common-score reserve may lose
native cancellation. Neither V16 nor summability alone proves the strict
signed history/coarse comparison.
