# Global native pair barriers for the actual arithmetic current

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **GAP34**.
Status: proved finite-stage original-height geometry, exact same-channel
transfer, and current-core mirror bound; independent audit requested.
The unrestricted theorem and the complementary current-velocity/source
history comparison remain open.

## G1. Exact native sources and the full exterior correction

Complete sources recovered and read:

- ZBU32, `research/2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
  blob **13364903477669cc33c67f721b252a011b191c57**;
- ZDH32, `research/2026-11-19-morning-continuation/notes/native_zero_birth_drift_preserving_exponential_history.md`,
  blob **5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78**;
- PMG34, `duality_posterior_mean_bridge_global_receiving_kernel.md`,
  blob **28ecbbb53a0fecdf012b5ba90d9ef59907bf3587**;
- MSG34, `mollification_mirror_schur_two_mark_geometry.md`,
  blob **616a33b81a313985455bd5f4588a0ac6f3de2456**;
- RCG34, `mollification_receiver_core_mirror_gain.md`,
  blob **6b55bc9f7bce0d1f69cb29620b80c5c61634ab29**.

At fixed alpha and classical index j, keep ZBU's LITERAL complete heights

    H_(i,j)(t,z)
      =[i+(1-2i)W_j(t,z)+G_i(t,z)+E_j(z)]/alpha,
    E_j=delta_j+2M_j[chi(v/R_j)+chi(x/R_j)],           (G1)

where `M_j>=1`, `|W_j|<=M_j` globally, chi is nonnegative, zero in the
unit ball and one outside the radius-two ball, and
`G_i>=exp(-c0 alpha)-1`. On the entire `|x|,|v|<=2R_j` box,
`|W_j-U_alpha|<=delta_j`. The exact native same-time metric and modulus are

    d0(z,z')=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8),
    |U_alpha(t,z)-U_alpha(t,z')|<=d0(z,z')^alpha.      (G2)

All H_(i,j) are nonnegative on the complete phase space in the legal
small-alpha range. Their actual source equation and original row remain
the ZDH ones; no new selection is made here.

## G2. Global pair barrier with no classical outer-receiver error

Define

    G_alpha(rho)=[2exp(-c0 alpha)-1-rho^alpha]_+/alpha. (G3)

For EVERY pair of phase points z,z' at the same permitted time,

    H_(0,j)(t,z)+H_(1,j)(t,z')>=G_alpha(d0(z,z')).      (G4)

If both points belong to the approximation box, their W_j difference
is at least `-d0(z,z')^alpha-2delta_j`. The two constant E_j terms
contribute at least `2delta_j` and cancel that approximation loss.
The two G_i terms contribute at least `2exp(-c0 alpha)-2`.
Adding the scalar 1 in H_0+H_1 gives G3 before its positive part;
nonnegativity supplies that positive part.

If either point is outside the box, one of its two cutoffs equals one.
For either colour its OWN height there is at least

    [M_j+exp(-c0 alpha)-1]/alpha
       >=exp(-c0 alpha)/alpha.                       (G5)

For colour one an additional scalar 1 is favorable. Since
`max G_alpha <=[2exp(-c0 alpha)-1]_+/alpha
              <=exp(-c0 alpha)/alpha`,
G5 alone proves G4; the other height is nonnegative. Arbitrarily large
true receiving velocities are therefore retained. There is no residual
spatial/velocity cutoff error in G4. The literal E_j correction is
essential; a merely local W_j approximation would not prove this.

ZDH uses exactly these heights, so G4 holds on its drift-preserving
law. For the concave cap `rho_M(h)=Mh/(M+h)`, it also gives

    rho_M(H_0(z))+rho_M(H_1(z'))
                    >=rho_M(G_alpha(d0(z,z'))).        (G6)

Indeed `rho_M(a)+rho_M(b)>=rho_M(a+b)` for a,b>=0. The nonzero
finite-M floor stays until the prescribed cap-removal limit.

## G3. Common-increment transfer through the actual PMG bridge

Use PMG34's posterior-mean bridge on each ORIGINAL mark, whose exogenous
size is Q and whose fraction is s. Put `q=Q(1-s)`. Its true conditional
endpoint law, before endpoint disclosure, obeys

    P_i(V_post in dv | actual current past)
       >=c_P gamma_(c_q q)(v-V_i)dv,                 (G7)

with structural `c_P,c_q>0`, uniformly in every row, state, Q>0 and
0<s<1. Here V_i is the ACTUAL current velocity. PMG5 first gives a
Gaussian with variance theta_i(1-s)/2; choosing a common structural
lower variance and comparing the centered Gaussian densities yields
G7 because theta_i/Q lies in a fixed positive interval.

Take any two full current histories at the same physical time, with
phase points `Z_i=(x_i,V_i)`. Their rows, incoming velocities and
auxiliary pasts may differ. Define the actual arithmetic capped heights

    A_i(s)=E[rho_M(H_(i,j)(t,x_i,V_post))
                                   | that actual current past].

The metric is invariant under common velocity translation:
`d0((x_0,V_0+z),(x_1,V_1+z))=d0(Z_0,Z_1)`.
Multiply G6 for this receiver pair by the ONE common Gaussian
`gamma_(c_q q)(z)` and integrate over ALL z. G7 proves

    A_0(s)+A_1(s)
       >=c_P rho_M(G_alpha(d0(Z_0,Z_1))).             (G8)

There is no normalized-state core, fraction restriction, velocity
matching condition or receiver tail. These conclusions rely on the
global finite-stage G4, not on extending a local modulus informally.

For the literal features `f_i=(1+tau A_i)^(-p)`, p,tau>0,

    f_0 f_1
       <=[1+tau c_P rho_M(G_alpha(d0(Z_0,Z_1)))]^(-p).
                                                               (G9)

After the prescribed cap limit rho_M becomes the identity. This is
an assertion on PMG's actual interior law. It does not relabel an old
stationary-dilation history, change an original endpoint, or alter the
physical source parent.

## G4. Stronger spatial barrier for matched current velocities

The explicit Gaussian lower bounds also imply, for every pair,

    A_0+A_1
       >=c exp[-C|V_0-V_1|^2/q]
            rho_M(G_alpha(|x_0-x_1|^(1/(1+sigma)))).   (G10)

Dominate both Gaussians in G7 by a smaller Gaussian centered at
`(V_0+V_1)/2`. The elementary square inequality costs only the factor
`c exp(-C|V_0-V_1|^2/q)`. The common endpoint velocities are now
identical, so G6 uses only spatial distance. Integrating its unit
Gaussian mass proves G10. In particular `|V_0-V_1|<=L_v sqrt(q)`
gives a constant c_(L_v)>0 independent of all physical clock scales.
All true exterior receivers remain in this estimate too.

## G5. Exact posterior-pair classifier on the current carrier

Fix the original incoming/current law and the future clock. In inverse
forecast coordinates the observation is

    Y=Z_current+N,
    Cov(N)=2b [[S2,-S1],[-S1,S0+q]] tensor I_d.        (G11)

Let the two actual colour priors have weights f_i and observed densities
n_i. The native application has ONE common raw parent; the argument
also allows two raw parents of masses M_i. With e=sqrt(n0 n1), use

    dPi=e(y)dy pi_0(dhistory_0|y)pi_1(dhistory_1|y).   (G12)

If a pair event implies `f_0 f_1<=epsilon`, its unnormalized numerator
N_event(y) is at most `epsilon p_0^O(y)p_1^O(y)`, where p_i^O are the
raw outputs. Also N_event<=n0 n1. Hence
`N_event/e<=sqrt(N_event)<=sqrt(epsilon)sqrt(p_0^O p_1^O)`, and

    Pi(event)<=sqrt(M_0M_1) sqrt(epsilon).             (G13)

Every posterior pair with current kinetic distance at most delta thus
has total mass at most

    sqrt(M_0M_1)
      [1+tau c_P rho_M(G_alpha(delta))]^(-p/2).        (G14)

G10 gives the corresponding spatial-near/velocity-matched bound.
No nearest-low-set selection or immutable-colour approximation is used.

On complementary pairs, the ONLY displacement from the actual current
centers is the independent Gaussian N. There is no additional reverse-
bridge noise `C(D_q-K)`: the receiving average was handled in G8/G10.
Gaussian pair-error bounds are applied conditional on the complete
clock before averaging, so their stable-tail powers are not halved.
For instance, if `|V_0-V_1|>L_v sqrt(q)`, one observed velocity residual
exceeds `L_v sqrt(q)/2`. Posterior Cauchy--Schwarz gives

    Pi(this event)<=C sqrt(M_0M_1)
          exp[-c L_v^2 q/(b(S0+q))].                 (G15)

This is exponentially small in 1/b when q dominates S0; the reverse
regime S0>>q is a real remaining term.

## G6. Spatial regression with an actual current-velocity core

Put `K=S2-S1^2/S0`, `c0=S0-S1^2/S2`,
`D_q=S2-S1^2/(S0+q)`, and `beta_r=S1/(S0+q)<=r`.
The regressed Gaussian `N_x+beta_r N_v` has covariance `2b D_q I`.
Restrict posterior pairs to both ACTUAL current velocities `|V_i|<=V`
and spatial separation `|x_0-x_1|>delta`. If `2rV<=delta/2`, their
deterministic regressed centers are separated by delta/2. At least
one regressed Gaussian residual exceeds delta/4, and

    Pi(far-x,current-core)
       <=C sqrt(M_0^core M_1^core)
                                exp[-c delta^2/(bD_q)].       (G16)

This pairwise estimate does not require globally separated supports.
One way to check the core masses is to enlarge each bad-residual
posterior integral only to its own core population and then use
Cauchy--Schwarz against the other core population. Gaussian noise
is independent of the actual current/colour weight, so its tail
multiplies the corresponding core mass exactly.

PMG10's actual current density upper bound gives, for an original
incoming parent of mass at most M,

    M_i^core<=C M min(1,V^d(Qs)^(-d/2)).               (G17)

No bounded-prevelocity condition is needed: a translated velocity ball
has the same volume and the density supremum is uniform. The common
original Q is retained and theta_i/Q is structurally bounded.

## G7. Exact Palm gain, including the early fraction

Let `a=sigma/2`, `nu(dQ)=c_a Q^(-1-a)dQ` and
`kappa_q=[2b(q+c0)]^(-1)`. Set eta=Qs and q=Q-eta. Keeping G17
BEFORE the original Palm integration produces

    w_V^cur(q)=c_a int_0^infinity (q+eta)^(-1-a)
                        min(1,V^d eta^(-d/2))deta.     (G18)

For every fixed `0<gamma<min(1,d/2)`,

    w_V^cur(q)<=C_gamma V^(2gamma)q^(-a-gamma),
    w_V^cur(q)<=C_a q^(-a).                           (G19)

The first follows from
`min(1,V^d eta^(-d/2))<=V^(2gamma)eta^(-gamma)` and the exact beta
integral `q^(-a-gamma)B(1-gamma,a+gamma)`. This includes ALL s near
zero; no endpoint factor Q^(-d/2) is substituted for current variance
Qs. The restriction gamma<1 is precisely the integrability at eta=0.

The deterministic identity
`D_q-K=S1^2 q/[S0(S0+q)]<=r^2 min(q,S0)` and MSG34's clock bounds yield

    E_future int w_V^cur(q)/(q+c0)1_(D_q-K>h)dq
       <=C_gamma r V^(2gamma)(r^2/h)^(2a+gamma),       (G20)

    E_future int w_V^cur(q)/(q+c0)1_(K>h)dq
       <=C r^2(r^2/h)^(3a).                           (G21)

For G20 the event requires q>h/r^2 and S0>h/r^2. Use
`1/(q+c0)<=1/q`, integrate G19, and apply
`P(S0>z)<=C r z^(-a)`. For G21 discard the core improvement, integrate
q to obtain C c0^(-a), use c0>=K/r^2, and apply the two-contribution
Schur tail. Neither step uses the infinite full stable first moment.

Split the Gaussian exponential in G16 over K and D_q-K, and use
Gaussian layer cake in G20--21. This proves

    H_far,core(r)
      :=E_future int nu(dQ) int_0^1 Q kappa_q
                                 Pi(far-x,current-core)ds
      <=C_gamma M [
          b^(3a-1)r^(2+6a)delta^(-6a)
          +b^(2a+gamma-1)V^(2gamma)
                  r^(1+4a+2gamma)delta^(-4a-2gamma)].   (G22)

Both terms gain a strict lag power over `r^(1+4a)` for fixed b,delta,V.
Only the Gaussian amplitude b appears; the endpoint-classifier
constant b+C is absent. After age integration to R and a physical
weight of mass O(R), the powers are R^(4+3sigma) and
R^(3+2sigma+2gamma). The b powers and V factor must remain if parameters
vary together; a growing V is not a fixed-core estimate.

## G8. Exact complementary terms and the remaining use

Let n_i^bad be the ACTUAL colour population with `|V_current|>V`.
The pair mass where either current leaves the core is at most

    int e(n_0^bad/n_0+n_1^bad/n_1)
       =2 sum_i int T_i(n)n_i^bad.                     (G23)

This keeps the actual output variation and current parent. A fixed
small mass is not freely integrable against the singular mirror
score. G15 also leaves its one-future-dominant regime. G14/G10 and
G22 control complementary near/far events but do not pay G23 or that
regime automatically.

At finite M the cap floor in G6 remains. The established order is the
classical limit at fixed alpha,M,positive lag, then cap removal, then
native/fine-window limits. G4--23 preserve original Q, all fractions,
the literal arithmetic height and every receiving value in that order.

The next action is a same-source payment of G23 and the one-future-
dominant part of G15, or a relative geometric comparison retaining
the native cohorts and their physical chronology. No unweighted
source budget or fresh physical process resolves that obligation here.
