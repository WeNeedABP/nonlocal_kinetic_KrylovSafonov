# Independent audit of the ancient soft-selector debit, with arbitrary softness

Date: 2026-10-30. Reviewer: /root/scalar_defect.
Verdict: **NO_GAP_FOUND** in
current_ancient_soft_selector_scaling_debit.md (ASD),
6881ee35c6701dd6890d38b8fbf77bb7fad0da4b, read in full.

The time-weight/source issue and dilation classifier loss were also
identified independently by root. The reviewer independently derived
the more general time-and-mark product below. It is an obstruction to
the specified absolute-majorant estimate, not a lower bound on the
actual signed forward defect or a target counterexample.

Complete supporting reads: AHB 1f03dfed40ed048469ae409ca9921d6bc36be82c;
CER scalar_regularized_extremal_actual_rows.md; LSP
fc5d60fc9df3e06617f88ccbd0804a31ef7549d0; OLU
dff516979027fa63cb85d0d789f7e5fd17514f06; and the actual NCF/SSN
threshold definitions 4590b4f1ea7698d90135d2d112aff62c77958577 and
bf8d3eeedd4af68b9520c275a3cb1a452ccefc33.

## ASA1. The soft law has its own unavoidable source term

The complementary CER row with denominator alpha eta(t)h(w) satisfies

    e(q-k)D U<=-(lambda/2)|D U|+(a/4)alpha eta(t)h(w).

The paired generator contributes one half. Its actual compensator
therefore includes the positive source
(a/8)alpha K_h integral_0^T eta, with K_h=integral h nu. The ancient
range estimate pays the endpoint deficit on this NEW law, but it does
not erase this source. Thus the total curvature bound is exactly of
the form alpha[L_alpha(T)+K_h integral eta].

AHB's hard selector has no corresponding positive source; it also has
no linear small-curvature bound for its coefficient deviation. Combining
its source-free estimate with the soft row's pointwise inequality would
change laws and omit a term. The actual NCF and SSN definitions use
eta(t)=(1+t)^(-1); their logarithmic source cost cannot be retained after
silently replacing this factor by one.

The forward collision defect under kinetic dilation has no remaining
factor 1/T: normalized time contributes 1/T and the normalized generator
contributes T. The three mark ranges in ASD2 give the stated
R^(-beta) ratio for h_beta, but either eta_min^(-1) or its accumulated
positive source pays back the proposed large-time gain.

## ASA2. Arbitrary time-and-mark softness has the same exact product floor

This strengthens ASD3 by allowing a positive deterministic softness
theta_T(t,w), rather than a separated product eta(t)h(w). Assume it is
even in w, integrable against dt nu, and positive wherever the test
increment below is nonzero. The same scalar selector algebra, with
denominator alpha theta_T, gives source budget

    S_T=integral_0^T integral theta_T(t,w)nu(dw)dt,

and total curvature at most C alpha[L_alpha(T)+S_T]. A finite-annulus
argument already suffices for this bookkeeping; any actual full-mark
construction must retain the same source.

Choose a nonzero smooth compact phase test
phi(s,x,v), supported in a fixed time subinterval of (0,1), and set

    R=T^(1/sigma),
    phi_T(t,x,v)=phi(t/T,x/R^(1+sigma),v/R),
    M_T(t,w)=sup_(x,v)|D_w phi_T(t,x,v)|,
    B_T=esssup_(t,w) M_T(t,w)/theta_T(t,w).

If B_T is infinite, this absolute comparison gives no finite estimate.
Otherwise its proposed curvature certificate has the form

    C B_T[L_alpha(T)+S_T].                          (ASA2.1)

The source product satisfies the exact lower bound

    B_T S_T >=integral_0^T integral M_T(t,w)nu(dw)dt
       =integral_0^1 integral
                      sup_(x,v)|D_z phi(s,x,v)|nu(dz)ds
       =:K_phi>0.                                 (ASA2.2)

The equality is stable scaling: dt=T ds, w=Rz, nu(dw)=R^(-sigma)nu(dz),
and R^sigma=T. Finiteness follows from the quadratic small-mark and
bounded large-mark estimates. Strict positivity holds for any nonzero
compact phase test with velocity dependence; a compact smooth function
affine in all velocity directions would be zero.

Thus optimizing ANY deterministic time/mark threshold cannot make
(ASA2.1) tend to zero. If B_T tends to zero, its source budget S_T must
grow at least as K_phi/B_T. This statement concerns the numeric upper
certificate: it does not show the actual signed integral is nonzero.
A cancellation using the exact nonlinear selector residual, rather
than its positive worst-case source bound, remains possible in principle.

## ASA3. The fixed power-tail threshold is quantitatively worse

For h_beta(w)=|w|^2 below one and |w|^beta above one, 0<beta<sigma,

    K_(h_beta)=|S^(d-1)|[(2-sigma)^(-1)+(sigma-beta)^(-1)].

On some fixed time subinterval the chosen nonzero test has a paired
increment bounded away from zero at a fixed normalized mark z_0.
For large R, w=Rz_0 gives a ratio at least c_phi R^(-beta), uniformly
for beta in a compact interval ending at sigma. For every separated
time weight eta, its supremum ratio times integral eta over that time
subinterval is at least a constant times its length. Consequently the
source part of this certificate is bounded below by

    c_phi K_(h_beta) T^(1-beta/sigma).              (ASA3.1)

This verifies the fixed-beta deterioration independently of choosing
a nonincreasing eta. Allowing beta to approach sigma does not remove
it: the tail integral contributes (sigma-beta)^(-1). Writing
epsilon=sigma-beta, the relevant factor is

    epsilon^(-1) exp[(epsilon/sigma)log T].

Its minimum, for large T in the admitted near-endpoint range, is a
constant times log T, attained at epsilon=sigma/log T. Other fixed
beta ranges have a larger power growth. This is again a property of
the stated absolute certificate, not a lower bound on the true defect.

## ASA4. LSP and OLU require more than a coefficient tending to one

Under the same dilation the original sharp bound exp(C alpha)d_k^alpha
becomes exp[(C+log R)alpha]d_k^alpha. The rescaled initial phase anchors
approach one another; the field values can remain zero and one, but
their separation is no longer a fixed-scale normalization.

The low/high receiver level separation in LSP is therefore

    r_epsilon >=R^(-(1+sigma))
                 exp[-(1+sigma)C-4(1+sigma)epsilon/alpha].

With epsilon proportional to alpha s, the Gaussian-noise error contains
R^(1+sigma)exp(-3s/4), and the receiver error contains the enlarged
deficit constant divided by s. In the favorable logarithmic horizon
budget that constant is O(log T). Therefore no fixed s independent of
alpha retains the original uniform risk estimate when T_alpha tends
to infinity.

Multiplying the field by R^(-alpha) restores the original sharp
coefficient but changes the upper anchor value to R^(-alpha). Its
deficit from the binary value one is approximately alpha log R when
alpha log R tends to zero. Renormalizing that anchor back to one
restores the same modulus loss. Replacing alpha by alpha log R is
also invalid at distances below one, where d^alpha>=d^(alpha log R).

ASD4's ramp diagnostic exactly checks this point: a zero-deficit bit
on two positions separated by R^(-(1+sigma)) can satisfy a sharp
coefficient R^alpha tending to one and still disappear in the weak
position limit. The example is explicitly static and not an admissible
research counterexample. It disproves only the proposed relaxation of
the quantitative LSP hypothesis.

The scalar forward estimate already fails at ASA1--3, before this
information passage. Even if a new signed identity pays that earlier
step, the fixed-scale classifier must be paid separately. Neither
obligation has been completed by the large-horizon diagonal.
