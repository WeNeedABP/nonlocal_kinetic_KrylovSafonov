# Increasing velocity-polynomial degree cannot generically pay the spatial transport loss

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: exact obstruction to a proposed entropy-iteration step, using the
ALL-TIME free-law SOC construction. It is not an endpoint-only example and
does not satisfy the stable lower bound. No target counterexample is claimed.

Inputs: `temporal_binary_regression_system.md` (TBR), source
`5cdf2d3b0e4ad31c7eae853d0fffbc2763effcdb`, and
`sublinear_observed_coercivity_free_law_obstruction.md` (SOC), source
`765f0b13ebfb46cf04fefff97ab0bd4f795ab44b`.

## PDO1. The exact best possible limit of increasing polynomial degree

At a fixed time, let Y=X+rG be the spatial observation with density kernel
phi_r, and observe the velocity V EXACTLY. Define

    F_*(r)=E Var(I|Y,V).

For every predictor P(Y,V), including every velocity polynomial with arbitrary
observation-dependent coefficients,

    E|I-P(Y,V)|^2>=F_*(r).                                 (PDO1.1)

Thus increasing the degree can only improve the polynomial residual down to
the full observed-phase Bayes risk. It cannot in general approach zero at a
fixed positive spatial observation scale.

In the bounded-jump finite-exponential-moment setting of TBR, polynomials are
dense in the conditional L2 velocity space for each fixed observation, so the
optimal degree-N residual actually decreases to F_*(r). Here is a direct
density check. If g is L2-orthogonal to all polynomials and the velocity law
has an exponential moment, then the signed measure g times that law has an
exponential moment in a smaller strip by Cauchy. Its Fourier transform is
analytic there and all its derivatives at zero vanish. Analytic uniqueness
and Fourier uniqueness force g=0. Positive bounded observation kernels
preserve the required conditional exponential moment. Dominated convergence
then passes the conditional polynomial approximation to the integrated risk,
since every residual is bounded above by the constant-predictor binary risk.

Only the lower bound (PDO1.1) is needed for the obstruction below; it holds
without any density theorem or polynomial approximation assumption.

## PDO2. A simple polynomial-tail contamination bound

For a polynomial spatial kernel of tail exponent b>1, suppose the two colored
phase populations restricted to |X|<=B have a nonzero common velocity
submeasure eta(dv). On any fixed compact observation interval |y|<=K,

    phi_r(y-X)>=c_(B,K,b) r^(b-1),       0<r<=1.

Both colored observed-phase measures therefore dominate
`c r^(b-1) 1_(|y|<=K)dy eta(dv)`. If q_0,q_1 are their densities with respect
to a common dominating measure, the binary risk density satisfies

    q_0q_1/(q_0+q_1)>=(1/2)min(q_0,q_1).

Consequently F_*(r)>=c r^(b-1). This applies uniformly on a finite time
interval to SOC by retaining one shared velocity atom and a compact initial
position event of positive mass under both colors.

For the NVC kernel, 1<b<sigma<2, this floor already prevents F_N(r)/r from
vanishing for any choice of degree. The next argument is stronger: it does
not rely on a heavy observation tail at all.

## PDO3. A slowly decaying Bayes floor for any locally positive spatial kernel

Use the SOC law with symmetric Bernoulli biases theta and 1-theta,
theta in (1/2,1), and with the same independent discrete dense velocity law
under both colors. Assume only that

    phi_r(z)=r^(-1)phi(z/r),
    phi(z)>=c_phi>0 for |z|<=1.                            (PDO3.1)

The kernel can be Gaussian, a lighter polynomial kernel, or a normalized
compactly supported kernel positive on [-1,1]. Fix one velocity atom v_j of
probability q_j>0 and the initial unit-cell component of SOC of weight pi_0>0.
Conditioning the observation on V=v_j makes its two relevant spatial laws
translations by t v_j of the two Bernoulli measures eta_0,eta_1. Additional
integer components only increase both nonnegative observation densities, so
they may be dropped for a lower bound on their harmonic overlap.

Let n be even and r_n=2^(-n). For any dyadic cylinder C of length r_n, and
any y-tv_j in C, all its points z obey |y-tv_j-z|<=r_n. Hence

    (eta_i*phi_(r_n))(y-tv_j)
                         >=c_phi r_n^(-1) eta_i(C).         (PDO3.2)

After taking the harmonic overlap and integrating over the translated cell,
this contributes at least a constant times

    min(eta_0(C),eta_1(C)).

Now retain only cylinders with exactly n/2 binary digits equal to one. On
every such cylinder the two masses are EQUAL:

    eta_0(C)=eta_1(C)=[theta(1-theta)]^(n/2).

There are binomial(n,n/2)>=c 2^n/sqrt(n) such cylinders. Their disjoint
observation cells therefore give

    F_*(r_n)
       >= c q_j pi_0 [2sqrt(theta(1-theta))]^n/sqrt(n)
       >= c r_n^gamma/sqrt(log(1/r_n)),
    gamma=-log_2[2sqrt(theta(1-theta))]>0.                  (PDO3.3)

All constants are uniform in physical time: translating by t v_j does not
change the integrated observation risk. For a general sufficiently small
r, choose even n with r/4<r_n<=r. Equation (PDO3.2) then has c_phi/r in
place of c_phi/r_n; integrating the cell loses at most a factor four.
Thus

    F_*(r)>=c r^gamma/sqrt(log(1/r))                        (PDO3.4)

for all small r and all times in the fixed finite horizon.

The exponent gamma tends to zero as theta decreases to 1/2. Choose theta
so that gamma<1. Then EVERY degree choice N=N(r), and indeed every predictor
depending on the exact V and noisy X, satisfies

    F_N(r)/r >=c r^(gamma-1)/sqrt(log(1/r)) ->infinity.       (PDO3.5)

An additional factor log(1/r) in the TBR transport estimate only makes this
obstruction stronger. Increasing the polynomial degree cannot remove it.

## PDO4. Exact scope of the failed iteration step

SOC has an actual conserved initial color visible from (t,X_t) for almost
every physical time, tagged full phase support, all exponential moments,
zero current sources, and observed Gram coercivity with an arbitrarily small
positive power. Thus this is not a fixed-endpoint encoding substituted for
an all-time label.

It lacks the positive stable jump source: V never changes. Accordingly this
note does NOT rule out an argument using the fresh quadratic source in TBR,
the full original-jump Gamma term, or NVC's retained-parent production.
It rules out only the proposed inference that the degree-independent small
residual ceiling and all-time label visibility, together with the generic
moment/support properties, permit choosing degree to make the existing
`r^(-1)F_N` transport bound vanish.

For an actual stable-law closure, one must prove an additional relation between
the positive jump production and the irreducible full-phase observation risk,
or find a signed transport cancellation stronger than the absolute remainder
bound in TBR. A polynomial-degree limit alone does neither.
