# A rank-sensitive small-power entropy with an actual source payment

Date: 2026-10-30. Author: `/root/matrix_pressure_trace`.
Status: exact matrix and observed-equation derivation; independent audit
requested. The ordered zero-base-heat/all-velocity-scale boundary remains
open. This is not a proof of base uniform integrability.

Input: the compact observable construction in
`geometry_compact_matrix_reaction_and_determinant_rectangle.md` (CMR),
Git blob `98a37464a1c94c05ebc4c17f92fbea8885248533`.
Here D=d+1>=2. Every velocity center is fixed while differentiating.

## RPE1. Normalized determinant power and its exact relative curvature

For M>0 put

    p=tr M,
    g_alpha(M)=D^(D alpha) p^(1-D alpha) (det M)^alpha,
    Phi_alpha(M)=p-g_alpha(M),        0<alpha<=1/(2D).

The weighted geometric-mean argument shows that g_alpha is concave,
homogeneous of degree one, and Loewner increasing. The determinant
arithmetic-geometric mean gives `0<g_alpha<=p`, so Phi_alpha is
nonnegative, convex and homogeneous. It has a continuous extension to
positive semidefinite matrices, with `Phi_alpha(M)=tr M` on nonzero
rank-deficient matrices.

For a symmetric direction J write

    q=tr J/p,
    K0=M^(-1/2)(J-qM)M^(-1/2).

Homogeneity eliminates qM from the Hessian. Differentiating the
logarithm of g_alpha on the trace-zero direction gives EXACTLY

    D^2 Phi_alpha(M)[J,J]
       =alpha g_alpha(M)
              [tr(K0^2)-alpha(tr K0)^2].                    (RPE1)

This is positive for alpha<=1/D. If `-cM<=J<=cM`, then |q|<=c and
`||K0||op<=2c`, so the right side is at most
`4D c^2 alpha g_alpha`.

For the entire compact current in CMR6, a slightly sharper summed
bound follows. Put `A_i=M^(-1/2)J_iM^(-1/2)` and
`q_i=tr J_i/p`. CMR6 gives `sum_i tr(A_i^2)<=4D`, while the scalar
weighted mean of z gives `sum_i q_i^2<=4`. Hence

    sum_i D^2Phi_alpha[J_i,J_i]<=16D alpha g_alpha.           (RPE2)

The retained factor is alpha times g_alpha, not merely alpha times
the trace. The distinction matters near a rank-deficient matrix.

The entropy current is also integrable. Its exact derivative is

    D Phi_alpha[J]
       =(1-z+D alpha z)tr J-alpha g_alpha tr(M^(-1)J),
    z=g_alpha/p.

Under `-cM<=J<=cM`, its absolute value is at most
`c[Phi_alpha+2D alpha p]`. Thus the fixed-center physical spatial
boundary can be removed using finite trace mass.

## RPE2. Two-sided positive gains give a uniform O(alpha) entropy cost

Suppose a positive gain matrix A satisfies

    c b I_D<=A<=C b I_D,       b>0,                        (RPE3)

with fixed c,C. Let `x_i=lambda_i(M)/p`, so sum x_i=1, and define

    L=-log(D^D product_i x_i)>=0,
    z=exp(-alpha L),
    S=sum_i x_i^(-1).

The exact source derivative is

    D Phi_alpha[A]
       =(1-z+D alpha z)tr A-alpha g_alpha tr(M^(-1)A).
                                                               (RPE4)

The elementary quantitative bound

    S>=D(D-1)exp[L/(D-1)]                                  (RPE5)

is useful here. Choose an eigenvalue x_max>=1/D and apply
arithmetic-geometric mean to the inverses of the remaining D-1
eigenvalues. Their product is x_max/(product_i x_i), which proves
RPE5. Since alpha<=1/(2D), it follows that

    zS>=D(D-1)exp[L/(2(D-1))].                             (RPE6)

Use `1-z<=alpha L`, `tr A<=DCb`, and the lower part of RPE3 in
the negative term of RPE4. Half of that negative term absorbs the
unbounded linear function of L. More explicitly,

    D Phi_alpha[A]
       <=C_* alpha b-(c/2)alpha b zS,                       (RPE7)

where a valid finite C_* depends only on D,c,C. For example one may
take

    C_*=D^2 C+2D(D-1)C log(4C/c).

Indeed the remaining positive expression is bounded by
`alpha b[DC L+D^2 C-(c/2)zS]`, and RPE6 pays its linear growth.
This argument does not replace the arbitrary anisotropy of A by an
isotropic equality.

There is also an entropy coercivity consequence:

    alpha zS >= (D/2)[(1-z)+alpha].                        (RPE8)

To see it, use `exp(y)>=1+y` in RPE6, with
`y=L/[2(D-1)]`, and again `1-z<=alpha L`.
If `b>=c_m p`, RPE8 makes `alpha b zS` control a positive structural
multiple of `Phi_alpha+alpha p`.

The scalar loss in CMR is FAVORABLE for this entropy:

    D Phi_alpha[-C0 M]=-C0 Phi_alpha.

There is no adverse fixed zeroth-order loss to be silently absorbed
into a smaller positive-source coefficient in this formulation.

## RPE3. Exact heat and physical entropy balance

Use CMR's observed matrices at center a and scale r. On a positive
base heat scale epsilon put

    H_alpha(t,epsilon)=integral_x Phi_alpha(M_epsilon),
    K_alpha(t,epsilon)=integral_x sum_i
        D^2Phi_alpha(M_epsilon)
                  [partial_i M_epsilon,partial_i M_epsilon],
    R_alpha(t,epsilon)=integral_x alpha b_epsilon z_epsilon S_epsilon.

Convexity gives `K_alpha=-partial_epsilon H_alpha>=0`. The same
bounded-trace cutoff argument as CMR9 justifies the integrated heat
identity on finite heat intervals; no raw singular matrix is
differentiated. CMR's gain is r^(-sigma) times a matrix satisfying
RPE3. Consequently the physical entropy equation and RPE2,RPE7 give

    partial_t H_alpha+(c/2)r^(-sigma)R_alpha
                              +C0 r^(-sigma)H_alpha
       <=C_* alpha r^(-sigma) integral b_epsilon
          +4sqrt(D) r sqrt[(alpha integral g_alpha)K_alpha].
                                                               (RPE9)

Both physical-time traces are retained. Since
`R_alpha>=c(alpha integral g_alpha+H_alpha)`, Young's inequality
can pay part of the actual source and leave

    partial_t H_alpha+c1 r^(-sigma)R_alpha
                              +C0 r^(-sigma)H_alpha
       <=C_* alpha r^(-sigma) integral b_epsilon
                             +C1 r^(sigma+2)K_alpha.        (RPE10)

This is an exact source-paid heat debit. It is not a bound at the raw
heat face: K_alpha can concentrate there.

## RPE4. A higher-power heat debit

There is a useful refinement that retains a power ratio. Choose

    0<alpha<=beta<=1/(2D).

For any matrix direction H, use the same trace-zero normalized matrix
K0 in RPE1. Since beta D<=1/2,

    D^2Phi_beta[H,H]>=(beta/2)g_beta tr(K0^2).

Together with RPE5 and
`g_alpha/g_beta=exp[(beta-alpha)L]`, this gives

    S^(-1) D^2Phi_alpha[H,H]
                    <=C_D(alpha/beta)D^2Phi_beta[H,H].       (RPE11)

The exponent is harmless because
`beta-alpha<=1/(2D)<1/(D-1)`. The current bound RPE2 divided by its
actual source has precisely the factor S^(-1), since b>=c_m p.
Thus pointwise Young followed by RPE11 pays the transport by a chosen
fraction of r^(-sigma)R_alpha and leaves the stronger debit

    C_D(alpha/beta) r^(sigma+2)K_beta.                     (RPE12)

No coefficient or matrix has been changed with alpha or beta; these
are two scalar entropies of the SAME observed moment matrix.

## RPE5. Isotropic temperature produces a favorable rank-entropy face

The normalized entropy is nonincreasing under isotropic addition:

    D Phi_alpha(M)[I_D]<=0.                               (RPE13)

Indeed `S>=D^2 exp(L/D)` by arithmetic-geometric mean. Therefore

    z[1-D alpha+(alpha/D)S]
       >=exp(-alpha L)[1-D alpha+D alpha exp(L/D)]>=1,

where weighted arithmetic-geometric mean uses `0<=D alpha<=1`.
RPE13 follows from RPE4 with A=I.

Now use CMR's temperature matrices

    M_eta=M+eta(tr M)I,
    J_eta=J+eta tr(J)I,
    A_eta=A+eta tr(A)I.

Their gain comparison is RPE3 with
`b_eta=(1+D eta)b`, and `b_eta>=c_m tr M_eta`. Split off half of
the lower isotropic gain, and apply RPE7 to the remaining still
elliptic gain. Using RPE13 and
`partial_eta Phi_alpha(M_eta)=(tr M)D Phi_alpha(M_eta)[I]`
gives an actual source upper bound of the form

    D Phi_alpha(M_eta)[A_eta]
       <=c2(1+D eta)partial_eta Phi_alpha(M_eta)
            +C2 alpha b_eta-c3 alpha b_eta z_eta S_eta.    (RPE14)

All c_j,C_j are positive structural constants. The last negative term
may still pay the physical transport through RPE12. After physical
space integration the resulting inequality is

    partial_t H_alpha
       -c2 r^(-sigma)(1+D eta)partial_eta H_alpha
       +C0 r^(-sigma)H_alpha+c4 r^(-sigma)R_alpha
       <=C2 alpha r^(-sigma) integral b_eta
                    +C3(alpha/beta)r^(sigma+2)K_beta.      (RPE15)

In particular the fine eta face now contains the NONNEGATIVE rank
entropy Phi_alpha, with the useful sign.

## RPE6. The complete center/time/temperature rectangle

Integrate centers with r^(-d), physical time on I=[t0,T], and
temperature on `0<eta<eta1`, where eta1 is a fixed structural
positive number, for example eta1=1. Use CMR11 for all center masses.
Write Hcal_alpha(r,epsilon,0) for the time-and-center integral of
the unregularized-temperature H_alpha, and set

    Vcal_beta(r,epsilon)
       =r^(-d)integral_da integral_I integral_0^eta1
                            H_beta(t,epsilon,eta)deta dt.

The coarse temperature face is O(alpha) times trace mass, uniformly
in the raw condition number. So are the temperature-averaged physical
endpoint entropies. To check the latter, the eigenvalues of M_eta
lie between eta p and `(1+D eta)p`, so

    Phi_alpha(M_eta)
       <=alpha (1+D eta)p D log[(1+D eta)/(D eta)]

for eta>0. This bound is integrable at zero eta. It remains valid
when raw M is rank deficient. Thus neither endpoint is replaced by an
unpaid inverse-pressure entropy.

Integrate the temperature drift in RPE15. Its contribution is

    c2 H_alpha(eta=0)
      -c2(1+D eta1)H_alpha(eta1)
      +c2 D integral_0^eta1 H_alpha deta.

The final term, the scalar loss and the residual actual source are
nonnegative on the left and may be retained or discarded. The result
is the reviewable rectangle estimate

    Hcal_alpha(r,epsilon,0)
       <=C alpha B(1+r^sigma+|I|)
          +C(alpha/beta)r^(2sigma+2)
                                   [-partial_epsilon Vcal_beta(r,epsilon)].
                                                               (RPE16)

Here B bounds the actual population mass on the fixed time interval.
One has

    0<=Vcal_beta(r,epsilon)<=C beta B |I|,
    -partial_epsilon Vcal_beta>=0.                         (RPE17)

The derivative sign comes from convexity and common heat observation.
Every matrix and current in the rectangle is actual; no new scalar
forward identification is used.

For a FIXED beta and positive heat scale, divide RPE16 by alpha and
let alpha decrease to zero. Monotone convergence in the scalar
function `(1-exp(-alpha L))/alpha` gives the logarithmic shape budget

    integral_(a,t,x) p L
       <=C B(1+r^sigma+|I|)
           +C r^(2sigma+2)
                      [-partial_epsilon(Vcal_beta/beta)],  (RPE18)

at heat scales where the right side is defined. This is a genuine
bounded-potential heat budget; it still permits an integrable
divergence as epsilon decreases to zero.

## RPE7. The exact unclosed boundary

For every FIXED alpha>0 and r>0, common observation of finite matrix
measures converges to the raw homogeneous entropy integral. At a
positive singular-base component the hyperplane polar makes
`Phi_alpha(M)=tr M`, independent of alpha. Center integration of this
trace recovers a fixed multiple of that singular base mass.

RPE16 bounds a positive-heat entropy by a small O(alpha) term and the
derivative of a bounded temperature potential. It does NOT bound that
derivative at epsilon=0 or justify removing r before the base heat.
A singular fine-heat layer is allowed by RPE16--18. In particular a
small O(alpha) Hessian coefficient does not itself exchange limits;
`geometry_rank_power_entropy_audit.md` gives an explicit static
exponentially thin boundary-layer diagnostic.

The new executable gate is to control the all-scale heat-potential
term in RPE16 through the actual equation, or to make it telescope
before the ordered raw-base limit. The compact positive gain, the
O(alpha) source cost, the higher-power heat factor alpha/beta, the
bounded physical endpoints, and the favorable temperature face are
now all explicit. The remaining base-heat/velocity-scale obligation
has not been discharged.
