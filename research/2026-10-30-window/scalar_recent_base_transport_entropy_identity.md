# Recent-base entropy: the exact transport commutator and source terms

Date: 2026-10-30. Proposed interface: /root. Formula, scope and
comparison reconstruction: /root/scalar_defect, independently checked
algebraically by /root before writing.
Status: exact regularized identity and conditional comparison bridge;
independent audit requested. No vanishing-commutator or unrestricted
transport uniqueness theorem is proved.

Inputs read in full: RCD, scalar_recent_cohort_covariance_trace_budget.md,
883317ab28d93ef52cc9f03d30dc763028048fb6; RSE,
scalar_recent_source_entropy_concentration.md,
27cfa85826d82e1dcf1447a959f7dddaac580156; CVR,
cutoff_cohort_volterra_and_reset_germ.md,
1f97f4d468bbab5e517fc7915cbe6a75963b1b65. The actual kernels of CVR
retain the hidden past and are not replaced by spatial Markov kernels.

## RTE1. Two exact base continuity equations

Let beta(dt,dx,dv) be an actual positive phase population with base
occupation m(dt,dx), velocity flux J(dt,dx), and nonnegative birth
source lambda(dt,dx). Suppose the flux is locally finite and

    partial_t m+div_x J=lambda.                         (RTE1.1)

For actual kinetic populations this is the spatial projection of the
forward equation: velocity jumps do not change a test depending only
on (t,x). All statements here are on an open time strip away from any
unrecorded initial or terminal boundary. An initial population is
retained through its time trace; it is not discarded.

Take a finite retained birth source lambda0<=lambda, with its actual
Gaussian receiving velocities and postbirth continuation kernels. Its
birth window has at least delta_max positive future horizon. For
0<delta<delta_max let C_delta be its normalized age-in-(0,delta)
cohort, and write n_delta for its base and K_delta for its velocity
flux. Let lambda_delta be the BASE measure of the same actual births
observed at exactly age delta, at their physical time s+delta.
Then

    partial_t n_delta+div_x K_delta
                      =(lambda0-lambda_delta)/delta.   (RTE1.2)

The receiving source lambda_delta is positive; it is not identified
with lambda0 or with the current base density.

To verify (RTE1.2), take a compact smooth base test phi. Along each
actual continuation, X is absolutely continuous and

    d phi(s+h,X_(s+h))/dh
                   =partial_t phi+V_(s+h).grad_x phi

for almost every h. Integrate h from zero to delta, then integrate the
finite birth measure. The two endpoints give precisely
(lambda_delta-lambda0)/delta when paired with phi. This is the weak
form of (RTE1.2). Local flux finiteness justifies the integrations.

The known phase domination delta C_delta<=beta implies the base
domination delta n_delta<=m and bounds its local absolute flux by
delta^-1 times beta's local absolute velocity flux. Thus no new first
velocity moment is needed for K_delta once the relevant local flux
bound for beta has been paid. If a localization creates killing or
boundary source measures, those must be included in (RTE1.1)--(RTE1.2);
the displayed source-free boundary convention is not retained silently.

## RTE2. Same smoothing and a positive regularization

Convolve ALL base quantities in (RTE1.1)--(RTE1.2) with the same
nonnegative compact smooth kernel kappa_epsilon in (t,x), inside a
slightly smaller time strip. Denote the smoothed quantities by m_epsilon,
J_epsilon,n_epsilon,K_epsilon,lambda_epsilon,
lambda0_epsilon,lambda_delta_epsilon. The equations remain exact.

Choose a fixed smooth strictly positive integrable function rho(x),
independent of time, and add an equal background to the two densities:

    m=m_epsilon+eta rho(x),
    n=n_epsilon+eta rho(x),
    J=J_epsilon,       K=K_epsilon,        eta>0.

For this section only, these simplified m,n,J,K denote the regularized
quantities. Since the background has zero time derivative and zero
assigned flux, their exact equations are

    partial_t m+div J=lambda_epsilon,
    partial_t n+div K=s_epsilon,
    s_epsilon=(lambda0_epsilon-lambda_delta_epsilon)/delta.
                                                            (RTE2.1)

Both m and n are strictly positive. On every compact substrip all
functions and their required derivatives are bounded. For delta<=1,
the original domination also gives n<=m/delta. No lower bound uniform
in eta is asserted.

## RTE3. Exact perspective entropy balance, including boundaries

Put

    r=n/m,
    E=n log r-n+m,
    F=K log r+(1-r)J.

Then the pointwise classical identity is

    partial_t E+div F
      =(K-rJ).grad log r
         +log r (lambda0_epsilon-lambda_delta_epsilon)/delta
         +(1-r)lambda_epsilon.                         (RTE3.1)

Indeed the partial derivatives of n log(n/m)-n+m with respect to n
and m are log r and 1-r. Substitute (RTE2.1) and use
grad(1-r)=-r grad log r. The two flux-gradient contributions combine
into exactly (K-rJ).grad log r, with the sign displayed above.

For every fixed spatial cutoff chi in C_c^infinity and any two interior
times t0<t1, integrating gives

    integral chi E(t1)-integral chi E(t0)
      =integral_(t0)^(t1) integral
          chi (K-rJ).grad log r
          +chi log r (lambda0_epsilon-lambda_delta_epsilon)/delta
          +chi (1-r)lambda_epsilon
          +grad chi . [K log r+(1-r)J].                 (RTE3.2)

The first line retains BOTH time traces, and the last line is the
spatial boundary flux. If the cutoff depends on time, add
integral (partial_t chi)E on the right. Equivalently the entire
formula can be tested distributionally with a compact time cutoff.
No global velocity first moment or vanishing flux at spatial infinity
is used in (RTE3.2).

The aged-source term has no automatic favorable sign: log r may be
negative where lambda_delta_epsilon is large. It cannot be dropped
merely because lambda_delta is positive. Nor may the incoming source
lambda0 be substituted for the total source lambda unless those two
retained measures actually coincide.

## RTE4. What monokineticity does and does not cancel

In dimension one, suppose for the moment that the ENTIRE relevant
unregularized population and its phase-dominated cohorts are supported
on V=b(t,x). Then J=b m and K=b n as measures BEFORE regularization.
At positive smoothing width, however, the commutator in (RTE3.1) is

    (b n)*kappa_epsilon
       -[(n*kappa_epsilon+eta rho)/(m*kappa_epsilon+eta rho)]
                                                   (b m)*kappa_epsilon.
                                                            (RTE4.1)

It does not vanish by the unregularized identities. In particular the
equal added background has zero assigned flux and is not an extra
monokinetic population; one must not replace J or K by b times the
augmented m or n.

Passing epsilon,eta to zero in (RTE3.2) would require control of this
commutator against grad log r, the two source-log terms, and the retained
boundary/time traces. Mere Borel measurability of b and equality of
the unregularized currents do not justify such a renormalization.

PSH gives monokineticity only on the SINGULAR base component in d=1.
Restricting a normal current to that component need not preserve a
continuity equation with controlled divergence. Thus (RTE4.1) is a
global monokinetic subcase, or applies to a subsystem whose own base
equations have first been verified. It is not obtained by formally
restricting (RTE1.1) to PSH's singular carrier. In higher dimensions
PSH supplies only an affine hyperplane, not a single velocity b.

## RTE5. An exact sufficient spatial comparison bridge

The following additional property would pay RSE's UI requirement. State
it explicitly instead of deriving it from a common kinetic row.
Suppose there is one positive LINEAR order-preserving spatial evolution
S_(s,t) on the relevant finite base measures such that:

1. The actual population has the positive variation-of-constants formula

       m_t=S_(s,t)m_s+integral_s^t S_(r,t)lambda_r dr.

2. The base measure of births from time s observed at time t is exactly
   S_(s,t)lambda0_s, for the SAME S_(s,t).
3. The source admits time disintegration and
   0<=lambda0_s<=A m_s for almost every s, with fixed finite A.

Then for almost every s<t,

    S_(s,t)lambda0_s <=A S_(s,t)m_s <=A m_t.

Averaging s=t-h over 0<h<delta proves

    n_delta,t<=A m_t.                                  (RTE5.1)

Source-window restrictions only shorten that age integral, so the bound
persists. In RSE's normalization the resulting base entropy is uniformly
bounded by log(A M/L), where M is the total base occupation mass and L
the retained birth mass. This contradicts RSE4 if that source charges
a positive affine-hyperplane carrier.

The positive linear evolution and the SAME-cohort property are the substantive
premises here. A common kinetic generator, or CVR's actual continuation
kernels retaining different hidden histories and fresh velocities, does
not supply them on spatial base measures. A justified spatial transport
comparison principle could imply such a representation, but none has
been established for the current arbitrary Borel monokinetic limit.

## RTE6. Exact next action

The source timing and entropy terms are now explicit. The next closing
estimate would have to use the original stable production to control
the transport commutator (RTE4.1), together with its source/time traces,
or to prove the common positive spatial comparison in RTE5 for the
ACTUAL cohorts. A formal cancellation before smoothing is insufficient.
No uniform recent-base entropy bound, carrier exclusion or Holder
resolution is inferred from this identity alone.
