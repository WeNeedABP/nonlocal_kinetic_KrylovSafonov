# The hybrid copy-current balance and an actual two-sign calibration

Date: 2026-11-03. Author: /root/intrinsic_pairing.
Status: new exact balance/transfer identity and actual-law sign countertest;
independent audit requested. The identity preserves EWR's necessary positive
current. It does not supply a favorable upper bound on that current.

## HCE1. Keep the two complete currents separate

Use HGT's full Q_N law and rare-gap hybrid phase population bar_mu, with the
immutable label I retained and the same independent reflected stable copy
as EWR/LVM. The hybrid's OWN copied phase densities are bar_p_Z,bar_q_Z;
their spatial marginals are bar_p,bar_q. Set

    bar_b=bar_q/bar_p,
    bar_N=int z bar_p_Z(dz),  bar_N1=int z bar_q_Z(dz),
    bar_Q=bar_N1-bar_b bar_N,
    bar_E_X(t,h)=int bar_q(t,h,y)^2/bar_p(t,h,y)dy.

All velocity moments here are the locally paid copied moments of LVM.
They are not global first moments at sigma<=1. The phase law bar_mu is
unnormalized and nonconservative, so a source term must enter its copied
spatial information balance.

This COPY current is distinct from HGT's original-r/RHF chart current.
Both are now well defined and close to their original-P counterparts, but
an equality between their local integrands is not asserted.

## HCE2. The exact nonconservative spatial perspective chain

Let q_i(dt,dx) be the spatial projection of the hybrid's true phase source
for color i. With the independent spatial copy kernel kappa_h, define

    s_i(dt,h,dy)=(kappa_h*q_i)(dt,dy),
    s=s_0+s_1.

The complete spatial balances, in the directed derivative D=partial_t-
partial_h, are

    D bar_p+partial_y bar_N=s,
    D bar_q+partial_y bar_N1=s_1.                    (HCE1)

Original velocity jump operators, INCLUDING the extra Q_N velocity channel,
have zero spatial mass and do not contribute to s_i. The true trim, return,
and genuine fidelity-death faces do contribute.

For F(p_0,p_1)=p_1^2/(p_0+p_1), its derivatives at positive total mass are

    partial_0 F=-b^2,
    partial_1 F=2b-b^2,
    |partial_i F|<=1.                               (HCE2)

At the diffuse part of the actual source, the perspective source is

    dS_E=2bar_b ds_1-bar_b^2 ds.

At a true time atom, let (p_0^-,p_1^-) and (p_0^+,p_1^+) be the TWO actual
copied spatial traces. The entropy atom is EXACTLY

    F(p_0^+,p_1^+)-F(p_0^-,p_1^-)
      =int_0^1 grad F(p^-+theta[p^+-p^-])
                                         dot (p^+-p^-)dtheta.   (HCE3)

Thus the whole addition/removal segment is retained. This is not a choice
of an arbitrary posterior value at a time atom. Both endpoint densities
are nonnegative; F extends continuously at the origin and the formula
can be obtained by positive denominator regularization there.

For each positive h the copy makes the spatial functions smooth and the
transport flux locally integrable. Time derivatives consist of their L1
transport part and a finite source measure. The ordinary BV chain rule,
first with a positive denominator and then by HCE2, gives the complete
distributional identity

    D(bar_b^2 bar_p)
      +partial_y(2bar_b bar_N1-bar_b^2 bar_N)
                      =2 partial_y bar_b bar_Q+S_E. (HCE4)

The same derivation includes singular-continuous source time measures by
their precise continuous BV representatives. Positive-h rectangles and
the actual one-sided temporal traces are retained throughout.

HCE2--3 imply the useful total-variation estimate

    |S_E|(dt,h,R_y)<=|q_0|_time(dt)+|q_1|_time(dt).   (HCE5)

Convolution by the positive mass-one kernel cannot increase those source
variations. The estimate is uniform in the copied horizon h>0.

## HCE3. Four faces and the exact hybrid source correction

Fix w(t,h)=exp[-a_0(t+h)], a_0>0, and a rectangle
[0,T] x [h_0,H] with h_0>0. LVM's positive local q>1 copied-velocity bound
passes to bar_mu by domination bar_mu<=mu_QN<=2mu_P. It therefore removes
the spatial entropy-flux boundary exactly as in EWR6, uniformly in h_0.
Define the complete signed hybrid copy current through that spatial-cutoff
limit:

    bar_W_w(h_0,H)=lim_(R->infinity)
       int_rectangle int 2 w chi_R(y)partial_y bar_b bar_Q dy dt dh.

Since Dw=0, HCE4 gives the EXACT identity

    bar_W_w(h_0,H)=B_w(bar_E_X)-int_rectangle w dS_E. (HCE6)

Here B_w is EWR1.1's full four-face functional. No physical or copied-horizon
face has been discarded. From HCE5,

    |int_rectangle w dS_E|
          <=[|q_0|+|q_1|]/a_0.                     (HCE7)

The colorwise spatial source of the full un-killed Q_N law is ZERO exactly.
Its added channel only changes velocity. For the alive law its spatial
source is its genuine colorwise negative death measure. HGT3 then yields

    |q_0|+|q_1|<=C/K+2N epsilon_N,
    epsilon_N=[exp(-L)-exp(-q)]/[1-exp(-q)].          (HCE8)

In particular the phase extra mass m_N is not needed in this spatial
source bound: its arrival and departure have the SAME actual position and
the SAME immutable color. This cancellation is exact before observation.

## HCE4. The hybrid inherits the complete original EWR current

Static perspective Lipschitz continuity HCE2 gives, for two unnormalized
colored spatial laws and any common independent copy,

    |E_X(mu)-E_X(eta)|<=||mu_0-eta_0||+||mu_1-eta_1||. (HCE9)

Compare the hybrid to the original conservative P law. The whole path-law
conditioning costs C delta_N, genuine fidelity removal costs C/K, and the
late missing mass is at most epsilon_N at EVERY time. Hence

    sup_(t,h>0)|bar_E_X(t,h)-E_X^P(t,h)|
                       <=C(delta_N+1/K+epsilon_N).   (HCE10)

One may improve the external physical faces when the hybrid equals the
full law there; that improvement is not needed for this uniform estimate.
Applying all four actual faces and HCE7--8 gives

    |bar_W_w(h_0,H)-W_w^P(h_0,H)|
           <=C[delta_N+1/K+N epsilon_N]/a_0.         (HCE11)

The estimate has NO lower-copy-horizon loss and no factor N multiplying
delta_N. Spatial cutoff is removed first at each positive h_0 for each
law, precisely as in EWR. This transfers the WHOLE signed current, not an
absolute local covariance integrand.

For an actual sharp failure family in EWR's precise MRP/PST scope, choose
the same fixed copy block and finite T as EWR6.3. Then, after taking N large
and K large in the lawful order, HCE11 preserves its necessary positive
lower bound:

    liminf_alpha bar_W_w(h_alpha,H)>=kappa_0/2

up to any explicitly retained vanishing approximation errors. Thus the
hybrid's small genuine source clock does not erase the current that EWR
requires. It localizes the remaining task to a favorable estimate of this
hybrid's OWN spatial-copy covariance, or a proved identity relating that
quantity to the paid original-profile chart work.

## HCE5. An actual full-stable law shows why a sign does not follow for free

The following calibration uses an actual admissible constant full stable
row, not a freely selected transport field. It tests only the proposed
inference from small hybrid sources and four-face transfer to a favorable
sign. It does not satisfy a sharp failure family's vanishing profile error
and is not a counterexample to the target regularity theorem.

In scalar dimension take a symmetric sigma-stable velocity L_t with

    E exp(i xi L_t)=exp[-A_0 t |xi|^sigma],  A_0>0,
    V_t=L_t,  X_t=X_0+int_0^t L_s ds.

Its row is a positive constant multiple of |w|^(-1-sigma), so the full
original lower floor and increment evenness are present. Take balanced
immutable labels with

    X_0=-d for I=0,  X_0=d for I=1,  V_0=0,  d>0.

Use EWR's independent reflected stable copy with amplitude A>0. Its spatial
component has the same symmetric stable sign law as the unreflected one.
The observed spatial coordinate has the exact representation

    O_x=X_0+S_theta,
    theta(t,h)=[A_0 t^(1+sigma)+A h^(1+sigma)]/(1+sigma),
    E exp(i xi S_theta)=exp[-theta |xi|^sigma].       (HCE12)

Let F_d(theta) be the copied binary information E[I|X_0+S_theta]^2 averaged
over that observation. Then E_X(t,h)=F_d(theta(t,h)). The function F_d is
strictly decreasing on theta>=0 for d>0. Indeed stable convolution makes
larger theta a further independent positive-density observation of the
smaller-theta output. Conditional variance gives monotonicity. Equality
would make the nonconstant smaller-noise posterior constant on every
conditional support; the stable transition density is strictly positive,
so equality is impossible. At theta=0 the information is 1/2; at positive
theta it is strictly smaller and at least 1/4. Continuity follows from the
same bounded conditional-information representation or the convolution
densities, with the distinct two-anchor zero-noise limit at theta=0.

Take the physical/copied square 0<=t,h<=T, with the same exponential weight.
The complete current at h=0 is understood only as the limit of the actual
positive-h_0 four-face formula. Boundedness and continuity of E_X justify
that limit. Directly grouping the FOUR faces gives

    W_square
      =int_0^T exp(-a_0 u)[E_X(u,0)-E_X(0,u)]du
        +exp(-a_0 T)int_0^T exp(-a_0 u)
                                      [E_X(T,u)-E_X(u,T)]du.    (HCE13)

If A>A_0, both brackets are nonnegative and are strictly positive on sets
of positive u measure:

    A_0 u^(1+sigma)<A u^(1+sigma),
    A_0 T^(1+sigma)+A u^(1+sigma)
                   <A_0 u^(1+sigma)+A T^(1+sigma),  u<T.

Since F_d decreases, HCE13 implies W_square>0. If A<A_0, both inequalities
reverse and W_square<0. For A=A_0, exchange symmetry gives W_square=0.
For A!=A_0 the same sign holds at all sufficiently small positive h_0,
by convergence of the exact four-face expression.

Thus a genuinely conservative, full-floor, constant-row law already has
either sign of the complete EWR spatial-copy current. No source was added
to that original law at all. Applying NIB/HGT source selection on any
buffered positive-age subinterval gives hybrid sources whose variation
tends to zero; HCE11 without fidelity killing preserves the same nonzero
sign. Merely placing almost all current mass after frequent true births
cannot change that exact conclusion.

This does not refute an estimate that ALSO uses the sharp original-profile
fidelity/energy premise. That premise is absent from this calibration and
must enter any successful favorable signed bound at a concrete step.

## HCE6. The remaining executable algebraic obligation

The exact new cancellation is velocity-source spatial conservation, HCE8;
the exact new bridge is the nonconservative four-face identity HCE6 and the
uniform signed transfer HCE11. What remains is not another boundary error:
it is the bulk conditional covariance

    bar_Q=bar_p Cov(I,V+c_h X | X+G_h^x, hybrid active),
    c_h=(sigma+1)/(sigma h),

paired with the hybrid posterior gradient and integrated in the prescribed
signed sense. HGT controls the physical original-threshold currents and
their true sources; it does not by itself represent this covariance as
their original-U work. A successful next identity must retain the same
copied posterior and price the physical-to-copy and threshold-gauge terms.
HCE13 is a concrete check against silently assigning a universal sign to
those terms before the original-profile premise is used.

## Frozen dependencies

- EWR, ../2026-11-02-evening/root_exponential_rectangle_current_reduction.md,
  blob eef042befe06f2fde5a5e206bba7b154bb39a08b: all four faces, exact signed
  spatial-cutoff convention, and the necessary sharp-family lower bound.
- LVM, ../2026-11-02-evening/trace_actual_local_velocity_moments.md,
  blob 40797f3c3ec8a4a9f71d73bba2a8ce2d14f80878: locally paid copied velocity
  moments, spatial continuity, and the entropy-flux boundary.
- NIB, alternative_near_identity_block_conditioning_and_current_transfer.md,
  blob 04b48a7b0b0181166032b649127b8db50910bbad: path-law total variation and
  the perspective Lipschitz calculation.
- HGT, pairing_rare_gap_hybrid_population_chart_transfer.md,
  blob 038f85d9f5412a958d99e8f9310c53f8ec7eed3c: exact missing/hybrid source,
  common-observation current transfer, and the retained prefix boundary debt.

The balance, atom convention and stable sign calibration are derived here.
They remain auxiliary; no full-target resolution is claimed.
