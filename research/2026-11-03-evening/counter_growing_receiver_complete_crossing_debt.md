# Optimizing the receiver radius strengthens the complete-crossing debt

Date: 2026-11-04. Author: /root/counterexample.
Status: complete auxiliary consequence; independent audit requested.
Abbreviation: GCD.

This changes the deterministic spatial proxy: its velocity averaging
radius grows with the sharp parameter. It does not improve WCD's
fixed-proxy exponent or contradict the generic fixed-weight sharpness
in WOT. The original laws, their initial tags, and their full rows
remain unchanged.

## GCD1. One family of common proxies and its natural weights

Work in dimension one, put q=1+sigma, and use the same clipped
ancient sharp field b_alpha=clip_[0,1] U_alpha. For R>=1 set

    m_(alpha,R)(t,x)=(1/(2R)) integral_(-R)^R b_alpha(t,x,y)dy,
    a_R(v)=(1+|v|/R)^(-q).                              (GCD1)

The profile m_(alpha,R) is common to both tags and to the original
MRP law P and the controlled TSC law Q. Only the measures used to
test its fidelity are law dependent. In particular a_R is a fixed
deterministic function of the CURRENT ORIGINAL velocity; it is not
a change of the physical measure.

Fix once and for all a compact positive-time interval J of length
at most one and a bounded nondegenerate spatial interval B. Define

    e_R=E integral_J 1_(X_t in B) a_R(V_t)
                                  |m_(alpha,R)(t,X_t)-I|dt. (GCD2)

All restart constants below are uniform in R. The initial law and
the positive tag masses are fixed. A fixed uniform positive phase
moment on the horizon supplies the same compact incoming event
of each tag, with mass at least p_*/2, at EVERY deterministic
restart. Enlarging the receiver average does not enlarge that
incoming event or its constants.

## GCD2. Exact radius dependence of the linear receiving estimate

Use the same finite channel as OLU/UCT,

    J_0(w)=j_0(1+|w|)^(-q).

For |y|<=R and R>=1,

    1+|y-v|<=1+R+|v|<=2R(1+|v|/R),
    J_0(y-v)>=j_0 2^(-q)R^(-q)a_R(v).

Since the tag i is binary and b_alpha takes values in [0,1],
absolute error is affine in b_alpha. Integrating over the receiver
interval therefore gives, at EVERY source velocity v,

    integral J_0(w)|b_alpha(t,x,v+w)-i|dw
       >=c R^(-sigma)a_R(v)|m_(alpha,R)(t,x)-i|.          (GCD3)

The source-velocity weight and its entire R dependence are explicit.
There is no discarded velocity tail.

On TSC's OWN law Q, UCT9 pays the full receiver integral by C alpha.
Consequently

    e_R^Q<=C alpha R^sigma.                              (GCD4)

On the original MRP law P, OLU1.2 with a record cap n gives a capped
bound C R^sigma(n+1)alpha. The unrecorded weighted deficit is at
most T P(N_T>=n), because a_R<=1. Choosing the same count as WCD4
therefore gives

    e_R^P<=C R^sigma alpha mathcal L(alpha),
    mathcal L(alpha)
       =1+log(2/alpha)/log(e+log(2/alpha)).              (GCD5)

Here the count tail is <=C alpha^2 and R>=1 absorbs that harmless
term. The count cap is only a record; the P dynamics never stop
or change after that cap. No Q estimate is transferred to P.

Thus both cases have the same algebraic form

    e_R<=C epsilon_alpha R^sigma,

with epsilon_alpha=alpha on Q and
epsilon_alpha=alpha mathcal L(alpha) on P.

## GCD3. The original one-jump estimate with the rescaled weight

Apply OJD after a deterministic restart s to an arbitrary cell
H=[s,s+h] contained in J and an arbitrary Borel set E subset B.
Its successful event has probability at least c h L^(-sigma),
where L=C_0/h. The final monotone segment covers at least half
of E with |V|<=3L. Its unweighted occupation is at least |E|/(6L).

On this SAME segment,

    a_R(V)>=(1+3L/R)^(-q).

Therefore the original weighted tagged measures satisfy

    mu_(i,R)(H x E)
      :=E integral_H 1_(I=i,X_t in E)a_R(V_t)dt
      >=c h^(2+sigma)(1+C_1/(hR))^(-q)|E|,             (GCD6)
      i=0,1.

The constants c,C_1 are independent of R,h,E. They depend on the
fixed time-space box, the structural bounds, and the fixed compact
restart data. The event may depend on E as in OJD; the measure
mu_(i,R) does not. Its time marginal is bounded by dt.

For fixed R=1 and small h this recovers the h^(3+2sigma) weighted
power in WCD. For hR bounded below, the extra speed weight stays
bounded below and the power is h^(2+sigma). This interpolation is
the only occupation change used here.

## GCD4. All cells and the radius optimization

Partition J into N equal time cells, h=|J|/N. Call x good for a
cell if m_(alpha,R)(.,x) takes both a value <=1/4 and a value >=3/4
there. Otherwise assign a tag with deficit >=1/4 throughout that
cell. The assigned spatial sets D_(j,i) are Borel, disjoint in tag
within each cell, and the cells are disjoint in time modulo endpoints
of zero weighted occupation. Exactly as in MCD3, (GCD6) gives

    sum_j |good_j|
      >=N|B|-C e_R N^(2+sigma)(1+C_2 N/R)^q.            (GCD7)

Every good cell contributes an ordered complete middle-band crossing.
Consequently, writing K_R for the integral over B of the complete
[1/4,3/4] crossing count of m_(alpha,R),

    K_R>=N|B|-C epsilon_alpha R^sigma
                            N^(2+sigma)(1+C_2 N/R)^q.  (GCD8)

It suffices for the error term to be at most N|B|/2 that

    epsilon_alpha R^sigma N^q(1+C_2 N/R)^q<=c_*.        (GCD9)

All spatial points and all time cells have been retained. In
particular the exponent in (GCD9) is one less than the exponent
of the corresponding single-cell deficit expression.

For fixed N, the radius-dependent factor is

    R^sigma(1+C_2 N/R)^q=(R+C_2 N)^q/R.

Its derivative vanishes at

    R=C_2 N/sigma,

and the derivative changes from negative to positive there.
Thus R comparable to N minimizes the displayed sufficient cost,
subject to R>=1. At this choice (GCD9) has the order

    epsilon_alpha N^(1+2sigma)<=c.                     (GCD10)

This is optimization of the paid estimate. It is not a claim that
no different mechanism could yield a stronger crossing theorem.

## GCD5. One explicit growing radius and the resulting debt

Choose

    R_alpha=epsilon_alpha^(-1/(1+2sigma)).              (GCD11)

For each fixed rectangle J x B, choose N=floor(c_Q R_alpha),
with one sufficiently small positive constant c_Q depending on
that rectangle and the structural/restart constants. For small
alpha, N is comparable to R_alpha and is at least one. Then

    epsilon_alpha R_alpha^sigma N^q
                               (1+C_2N/R_alpha)^q
        <=c_Q^q(1+C_2c_Q)^q,

because epsilon_alpha R_alpha^(1+2sigma)=1. Decrease c_Q so
that (GCD9) holds. Formula (GCD8) proves

    K_(R_alpha)>=c_Q epsilon_alpha^(-1/(1+2sigma))-C_Q,

    integral_B TV^(1/16)(m_(alpha,R_alpha)(.,x);J)dx
             >=c_Q epsilon_alpha^(-1/(1+2sigma))-C_Q.  (GCD12)

The second line follows by concatenating the crossing pairs,
each of which contributes at least 7/16 to truncated variation.
The usual subtractive constant covers the remaining bounded
parameter range. Measurability is the continuous-section argument
already checked in MCD3; changing R with alpha does not change it.

In particular, on Q the growing common average with

    R_alpha=alpha^(-1/(1+2sigma))

has at least order alpha^(-1/(1+2sigma)) integrated complete
temporal crossings on EVERY fixed interior rectangle. This is
stronger in power than WCD's fixed-receiver exponent, but it is
a statement about a DIFFERENT, expanding-receiver proxy. The
original-P version uses epsilon_alpha=alpha mathcal L(alpha).

For either choice the associated weighted fidelity still tends
to zero:

    epsilon_alpha R_alpha^sigma
                   =epsilon_alpha^((1+sigma)/(1+2sigma)). (GCD13)

## GCD6. Expanding receivers, smooth averages, and the true range error

The ancient sharp package is globally defined with its true velocity
exterior. On a fixed time-space rectangle and |v|<=R, STE/AHB's
two-anchor envelope gives

    dist(U_alpha(t,x,v),[0,1])
       <=C_Q alpha[1+log(2+R)](2+R)^alpha.              (GCD14)

Both choices in (GCD11) grow at most polynomially in 1/alpha.
Hence alpha log(2+R_alpha)->0, (2+R_alpha)^alpha is bounded,
and the clipped and unclipped averages differ uniformly by

    O_Q(alpha log(2/alpha))=o(1).                       (GCD15)

This pays the expanding true receiver ball explicitly; an O(alpha)
error valid only on a fixed velocity compact was not reused at R_alpha.
For sufficiently small alpha every clipped [1/4,3/4] crossing
therefore remains an unclipped [5/16,11/16] crossing. CTD's perturbation
inequality also transfers the truncated-variation debt to threshold
1/32 once twice the uniform error is <=1/32.

The same proof works for one fixed smooth shape psi>=0, supported
in [-1,1], with integral one, dilated as psi_R(y)=R^(-1)psi(y/R).
Its sup norm is O(1/R), so (GCD3) has exactly the same R^(-sigma)
factor. All constants may depend on that fixed shape.

## GCD7. Exact sources and remaining obligation

- OJD, root_one_jump_spatial_domination.md,
  1ae2662f9af83a633d39a78b2e6177c4411e6ba3, and independent audit
  counter_audit_one_jump_spatial_domination.md,
  1035e8554aa9e1e9d00c2e4c042ab06c06bfdb8a.
- MCD, counter_all_cells_fixed_amplitude_debt.md,
  46da6108e81f64363a25ed307fab56c3e7a34a2a: all-cell counting.
- WCD, comm_weighted_complete_crossing_debt.md,
  9c510d0b8d43dafac3c1d0989647a310a2057c11, and independent audit
  counter_audit_weighted_complete_crossing_debt.md,
  fe3e7ae4ff0c923ca424193bd3c3f4a13e8199c6: fixed-weight predecessor.
- UCT, defect_controlled_curvature_uncapped_spatial_trace.md,
  1efa64a567829cba3b575c59c958dcdd58a5fbd6: Q's own uncapped receiver
  budget, with its full raw-curvature and true-tail premises.
- OLU, ../2026-10-29-window/binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06: original-P capped receiver
  budget and its unchanged count tail.
- AHB, ../2026-10-30-window/current_ancient_horizon_curvature_budget.md,
  1f03dfed40ed048469ae409ca9921d6bc36be82c: globally available sharp
  field, own-law moments, and the true growing-velocity range bound.

This optimization neither establishes a complete-crossing upper bound
nor controls a new source-curvature integral. The averaged transport
flux now samples velocities of order R_alpha, so an attempted upper
estimate must retain that radius dependence. No improved result for
the fixed-radius proxy is inferred. The exact unrestricted Holder
target remains unresolved.
