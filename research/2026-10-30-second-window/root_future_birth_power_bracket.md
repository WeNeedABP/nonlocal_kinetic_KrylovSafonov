# A localized small-power budget for future-birth bridge currents

Date: 2026-10-30. Author: `/root`.
Status: complete auxiliary derivation; independent audit requested.
This extends FEB to powers 1<p<=2 and pays the same actual endpoint
posterior currents in a relative-power energy. It does not estimate the
incoming-history current or provide a physical rectangle.

## FPB1. General positive-supermartingale lemma

Use precisely FEB1's hypotheses on [a,b]:

    R=R_a+(M-M_a)-(D-D_a),  0<=R<=K,  R_b=0,

where K is deterministic, M is a true square-integrable martingale,
and D is continuous predictable increasing and integrable. Write
m=E R_a=E(D_b-D_a). For 1<p<=2 set Phi_p(r)=r^p and

    D_p(y,x)=y^p-x^p-p x^(p-1)(y-x).

Its convex Ito bracket is

    A_p=(p(p-1)/2) integral R_-^(p-2)d<M^c>
                         +sum_(a<s<=b) D_p(R_s,R_(s-)).

At zero the continuous term is defined by positive regularization.
Then

    E A_p <=p K^(p-1)m-m^p <=(p-1)K^p.             (FPB1)

Proof: apply Ito to
Phi_(p,delta)(r)=(r+delta)^p-delta^p. Its derivative is bounded on
[0,K], and its second derivative increases as delta decreases to zero.
Because R_b=0,

    E A_(p,delta)
       =-E Phi_(p,delta)(R_a)
                    +E integral Phi_(p,delta)'(R_-)dD
       <=-Phi_(p,delta)(m)+p(K+delta)^(p-1)m.

The jump Bregman terms increase too: their integral remainder has
the positive factor p(p-1)(x+theta(y-x)+delta)^(p-2).
Monotone convergence proves the first inequality in FPB1. The function
p K^(p-1)m-m^p is increasing for 0<=m<=K and has maximum
(p-1)K^p. Localization, if used, is removed as in FEB; no logarithm
or division by R has been substituted without a positive limit.

## FPB2. Two useful convexity properties, with their exact range

For 1<p<=2, adding a common nonnegative background contracts the
Bregman divergence:

    D_p(c+y,c+x)<=D_p(y,x),       c,x,y>=0.          (FPB2)

This follows from its integral remainder and the decreasing function
r^(p-2). Also D_p is jointly convex in (y,x). For positive x,y its
Hessian has positive diagonal entries and determinant proportional to

    t^(p-2)[(p-1)+(2-p)t]-1,       t=y/x.

Put q=2-p in [0,1). Weighted arithmetic-geometric mean gives
(1-q)+q t>=t^q, proving the determinant nonnegative. Continuous
extension gives joint convexity on the closed nonnegative quadrant.
For p=2 this is simply (y-x)^2. Both conclusions are specific to the
displayed power range; they are not asserted for p>2.

## FPB3. Actual endpoint posterior power energy

At an actual jump retain the same admissible incoming data and actual
endpoint law as FEB3. Let c=R_(j-), let rho be the normalized bounded
even Gaussian-tilt density, and let

    b_j(w)=E[R_j|incoming data,W_j=w],
    m_j=integral b_j rho=E[R_j|incoming data].

Conditional Jensen and the Bregman identity give

    integral b_j^p rho-m_j^p
       <=E[R_j^p|incoming data]-m_j^p
       =E[D_p(R_j,c)|incoming data]-D_p(m_j,c)
       <=E[D_p(R_j,c)|incoming data].                (FPB3)

No assumption m_j=c is required for this energy inequality. As in FEB,
a chronological state equation must retain a left-weight source when
that equality fails.

Use UMR's actual stationary Markov Stein realization and write

    h_u(y)=P_(-log u)b_j(y/sqrt(u)),
    rho_u(y)=u^(-d/2)rho(y/sqrt(u)),
    J_u=rho_u tau(y/sqrt(u)) grad_y h_u.

The weak endpoint-weighted equation is EWB3. Its power energy is

    integral_0^1 integral rho_u h_u^(p-2)
                                |grad h_u|_tau^2 dy du
       =2/[p(p-1)] [integral b_j^p rho-m_j^p].        (FPB4)

To prove it, first replace b_j by b_j+delta. Reversibility and the
Dirichlet-form chain rule give

    -d/dt integral (P_t b_j+delta)^p rho
       =(p(p-1)/2) integral (P_t b_j+delta)^(p-2)
                                      |grad P_t b_j|_tau^2 rho.

The spectral gap gives convergence to m_j, and boundedness gives
convergence of the power. Integrate on [0,infinity), use u=exp(-t)
and the dilation gradient, and then decrease delta to zero. This
establishes FPB4, including the energy interpretation on the zero set.

Sum FPB3 over finitely many actual jumps and increase the collection.
FPB1 and nonnegativity yield

    E sum_j integral_0^1 integral rho_(j,u) h_(j,u)^(p-2)
                              |grad h_(j,u)|_tau^2 dy du
                                      <=2 K^p/p.     (FPB5)

This is the actual endpoint-posterior bridge, with its permitted
conditioning. It is not an arbitrary endpoint kernel replacing the
physical jump. Velocity and operational-time scaling are exactly as
in EWB4: the energy written as
nu^(p-2)rho^(1-p) J^T C^(-1)J is invariant, where nu=rho h
and C is the actual bridge covariance rate. The underlying reference
density rho must be retained in this power expression.

## FPB4. Mixtures, old populations, and a nonnegative recent background

For 1<p<=2 the scalar/vector function

    (n,m,J) -> |J|^2/[n^(2-p)m^(p-1)]                (FPB6)

is convex and positively homogeneous of degree one, with its usual
lower-semicontinuous boundary values. Indeed n^(2-p)m^(p-1) is
concave and homogeneous; |J|^2/a is jointly convex and decreasing in
a>0. Combining these two properties proves the stated convexity.

For each retained history component let its old density be G rho,
where G>=1, and its recent density be (c+h)rho, where c>=0. The
additional current J from the future remainder is rho C grad h in
the corresponding physical coordinates. Its contribution to FPB6 is

    rho (c+h)^(p-2)G^(1-p) |C grad h|^2
       <=rho h^(p-2)|C grad h|^2
       <=L rho h^(p-2)|grad h|_C^2,                  (FPB7)

if C<=L Id. This uses the negative exponent p-2 and G>=1. The same
bound survives common observation and mixing over histories by
FPB6. If the histories have different C, apply the ordinary-vector
bound in FPB7 before mixing; no common posterior covariance is
assumed. SDK/SLC give the required uniform upper covariance rate
under their fixed structural normalization.

Thus the relative-power energy of the summed FUTURE-REMAINDER current
is bounded by C K^p. Other currents of the recent population are not
included. In particular this statement does not estimate the centered
increment/history current in WIC/BCI.

## FPB5. Reduced-clock future-birth application and remaining interface

NAC conditions only on the non-A clock. Its finite A compensator is
unchanged, and the future-birth remainder on [t-epsilon,t] satisfies
the hypotheses above with the deterministic cap

    K=a_max(1-exp(-epsilon/h))
                           <=a_max min(epsilon/h,1). (FPB8)

Its non-A atom times are predictable in that filtration and its drift
is continuous, so the posterior bridges also have m_j=R_(j-) there.
There is no left-edge mean source on these non-A bridges. The old
terminal weight is between one and two, and the recent terminal
weight is a nonnegative predictable background plus R. FPB5--7 give
their summed future-remainder relative-power current energy at most

    C_p [1-exp(-epsilon/h)]^p.                       (FPB9)

For fixed h and p>1, the strip-averaged error is consequently at most
C_p epsilon^(p-1)/h^p and tends to zero as epsilon decreases to zero.
This limit keeps h fixed; it is not a simultaneous zero-age assertion.
Finite A range jumps, physical terminal derivatives, and any remaining
history current must still be carried in the full equation. Applying
Young's inequality also requires a positive matching relative-power
Fisher term in that SAME equation. FPB9 alone provides no transport
bound and no scalar forward identity.

Sources: `root_future_birth_entropy_bracket.md` (FEB),
`root_endpoint_weighted_bridge_flux.md` (EWB),
`root_universal_markov_stein_realization.md` (UMR), and
`clock_reduced_nonbirth_clock_entropy.md` (NAC). The exact unrestricted
Holder target remains unresolved.
