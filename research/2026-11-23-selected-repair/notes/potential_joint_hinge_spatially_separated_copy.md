# The separated copy channel for the adaptive joint hinge risk

Date: 23 November 2026 UTC. Author: `/root/repository_history`.
Identifier: **HFC37**.
Status: proved restricted-pair stability and separated-copy estimate;
independent audit requested. The nearby-source copy comparison is open.

## 1. Exact sources and the actual adaptive decision

Use HPE37, `root_joint_hinge_pair_and_native_endpoints.md`, exact
`988fa0496328671ae425faede1f9ee56f8c767c1`; HSL37,
`potential_joint_hinge_actual_slo_law.md`, exact
`7a6ca0eca9566c36bd31aef0cc2f789ce284c7c5`; and SFC37,
`potential_spatially_separated_filtered_copy_bound.md`, exact
`46cf5bf54a2f1987850ba711bb94bfdfc6c90819`.
The all-mark Gaussian/CFC estimate is SFC's. The new point proved
here is its validity for the hinge's adaptive decision and changing
balanced-pair denominator, rather than FBO's quotient denominator.

Fix an actual source-feasible marginal mu, positive entrance feature
masses, observer N, time t, and current physical chart. Set

    c_i(z)=1-h_i(z)/L,
    P_0(z)= (c_0(z)-theta_y)_+,
    P_1(z)= (c_1(z)+theta_y)_+,
    A(y)=int k(y-z)P_0(z)mu(dz)
        =int k(y-z)P_1(z)mu(dz)>0.                     (H1)

The decision theta_y is the ACTUAL unique hinge minimizer for k.
It is recomputed whenever k changes. At one source P_0+P_1<=2,
and on an active ordered opposite pair

    P_0(z_0)+P_1(z_1)=c_0(z_0)+c_1(z_1) in (0,2].     (H2)

For a fixed measurable pair set E, independent of the kernel and
decision, define

    F_E(k)=int dy [int_E k(y-z_0)k(y-z_1)
               P_0(z_0)P_1(z_1)[c_0(z_0)+c_1(z_1)]
               mu(dz_0)mu(dz_1)]/A(y).                (H3)

This is nonnegative and additive over a partition of pair space.
For E equal to all pairs it is the full hinge risk. It need not
itself be a concave functional; no concavity of F_E is used below.

## 2. A uniform L1 stability bound, including decision variation

Let k_s=(1-s)k_0+s k_1 be positive kernels, 0<=s<=1. At a fixed
output y, write N_s for the numerator of H3 and put

    M_i=int k_s 1_(P_i>0)dmu, M=M_0+M_1,
    e_i=int |k_1-k_0| P_i dmu, e=e_0+e_1.              (H4)

Both entrance feature masses remain positive under each positive
kernel. HSL's strict monotonicity therefore makes theta_s locally
Lipschitz in s at this output. Differentiating the balancing equation
at almost every s gives

    |theta_s'|<=e/M.                                   (H5)

Here M>0. The positive-part chain rule is valid almost everywhere;
one does not assign a second derivative at a hinge threshold. The
strict monotonicity constant is positive on the compact s interval,
although it may depend on y and the two kernels.

To differentiate the quotient off the balancing surface use the
extension A=(A_0+A_1)/2. Along the actual minimizer A_0=A_1=A, so
this is exactly the denominator in H3. Holding theta fixed gives

    |partial_s N|<=2A e, |partial_s A|<=e/2.

Holding k fixed gives

    |partial_theta N|<=2A M,
    |partial_theta A|<=M/2.                            (H6)

The factor two in these estimates is the upper bound in H2. Its
margin c_0+c_1 is INDEPENDENT of theta on active pairs. This avoids
an extra changing-margin term. Since 0<=N<=2A^2, H6 gives

    |partial_s(N/A)|<=3e,
    |partial_theta(N/A)|<=3M.

Combining this with H5 proves

    |d_s(N_s/A_s)|<=6e
                      <=12 int |k_1(y-z)-k_0(y-z)|mu(dz).

Integration over s,y yields the uniform bound

    |F_E(k_1)-F_E(k_0)|<=12 ||k_1-k_0||_1.             (H7)

Both the adaptive decision and balanced denominator have been
included. There is no inverse feature-mass constant in H7.

## 3. Literal current-time covariance copy and separated source pairs

Set E_far={|x_0-x_1|>=rho} in the CURRENT physical source chart,
with fixed rho>0. Let K=K_Sigma and either k=K or k=wK with the
USP weight w=exp(-gamma P_N), 0<w<=1. The literal boundary-copy
kernel is

    k_b^+=w K_(Sigma+b L_t L_t^T).                     (H8)

The weight is the SAME before and after this boundary insertion:
USP's future-only potential does not depend on a mark at t. H8 is
not replaced by (wK)*G_b. Both kernels in H8 use their own actual
hinge minimizers in H3.

After the free-to-current shear, L_t=(0,I)^T. Adding b L_t L_t^T
therefore leaves the spatial Gaussian marginal exactly unchanged.
An E_far pair has at least one own spatial noise of size rho/2.
The hinge loss-weighted pair in H3 has each one-slot marginal
bounded by 4k(y-z)mu(dz)dy, by H2 and P_i<=2. Consequently, for
every b>=0,

    0<=F_far(k_b^+)<=epsilon_N,
    epsilon_N=min(1,C exp[-c rho^2/r_x(N)^2]),           (H9)

where enlarging C permits the bound by one: the hinge's optimized
value is at most its value at theta=0, which is int k(g_0+g_1)dmu
and is at most one. The same estimate holds at b=0. The constants
in the Gaussian tail bound are structural.

Let kappa^2 I=L_t^T Sigma^{-1}L_t. Gaussian differentiation and
w<=1 give

    ||k_b^+-k||_1<=C min(b kappa^2,1).                 (H10)

H7, H9, and the actual cap b=min(s,b_cap(t)) imply

    [F_far(k_b^+)-F_far(k)]_+
                    <=min(epsilon_N,C s kappa^2).     (H11)

This controls small marks by genuine receiving variation. It does
not multiply a fixed tail bound by the infinite small-mark rate.

## 4. All variance marks and the annealed estimate

Write beta=sigma/2 in (0,1). Integration over the FULL variance
Levy measure, including marks beyond the cap, gives

    int_0^infty min(epsilon_N,C s kappa^2)s^(-1-beta)ds
                  <=C kappa^sigma epsilon_N^(1-beta). (H12)

This elementary split is at s=epsilon_N/(C kappa^2). CFC has

    r_x(N)^2<=h^(2+2/sigma) Q_N,
    kappa^sigma=h^(-1) g_N^beta,

with all positive exponential moments of Q_N and all positive
moments of g_N. For A=rho h^(-1-1/sigma), split Q_N<=A and Q_N>A,
and use Cauchy--Schwarz on the second event, exactly as in SFC.
For all h>0 the resulting ACTUAL separated-copy debit obeys

    -E_N Copy F_far
         >=-(C/h) exp[-c rho h^(-1-1/sigma)].           (H13)

The harmless constant covers A<=1. The same estimate applies to
Gaussian and unnormalized USP observers at fixed structural
intensity and cap. No normalized-kernel statement is made.

For rho_L=exp(-C_L L), L=ell log H and h<=H^(-a_0), this is
super-small whenever a_0(1+1/sigma)>C_L ell. Its time integral on
that fine band is likewise super-small. At earlier macroscopic
ages H13 need not be small; no whole-history small error is claimed.

## 5. Exact adaptation and the remaining near channel

At a fixed output write theta for the old decision, theta_b for
the new one, and P_i,P_i^b for their amplitudes evaluated at the
same original source heights. Squared-hinge Bregman calculus and
the new Euler equation give the exact finite-copy identity

    F(k_b^+)-F(k)=int mu(dz)dy (k_b^+-k) phi(h(z),theta_y)
                                  -D_b,
    D_b=int mu(dz)dy k_b^+
                    [phi(h(z),theta_y)-phi(h(z),theta_(b,y))]
        >=int mu(dz)dy k_b^+ sum_i |P_i-P_i^b|^2>=0.   (H14)

The lower bound follows from
`(x_+)^2-(y_+)^2-2y_+(x-y)>=(x_+-y_+)^2`.
Thus changing decisions does have a retained positive adaptation
defect. It cannot be counted twice: the exact removed copy is
already -F(k_b^+)+F(k), or equivalently the negative old linear
kernel increment plus D_b.

The underlying FULL hinge pair has the exact source marginals of
HPE, int Pi(J_0+J_1)=sum int k P_i J_i. Restricting it to E_near
reduces its marginals; consequently
`int_(E_near)(J_0+J_1)dPi<=sum int k P_i J_i`, not equality in
general. Native common-velocity receiving constraints can be tested
on this restricted pair and paid by that full nonnegative source.
H13 pays the separated channel and H14 records the genuine
adaptation available for changes of P_i, but neither identity
compares the nearby-source copy to the full physical joint
height/decision Bregman reserve. That complete comparison remains
unproved.

Version record: the first frozen text, exact
`8c4b375186a4752771707fde354e5cbf10338705`, is preserved byte for
byte at `../versions/potential_joint_hinge_spatially_separated_copy_8c4b3751.md`.
The present revision corrects the final paragraph's description of
the restricted pair marginals, as independently flagged by the root
and challenge audits. It changes no estimate in sections 1--4.
