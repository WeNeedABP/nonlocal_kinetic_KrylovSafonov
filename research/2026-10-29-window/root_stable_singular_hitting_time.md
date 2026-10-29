# A full stable Borel kinetic law can have a singular transverse hitting-time law

Date: 2026-10-29. Author: `/root`, integrating interfaces with
`/root/coupling` and `/root/receiver_trace`.
Status: complete candidate, independent composition audit requested.
**This obstructs a universal single-curve trace lemma.
It is NOT a counterexample to the classical Holder target.**

## SHT1. Exact conclusion and inputs

There exist fixed 0<lambda<Lambda, a Borel increment-even kernel
k(t,x,v,w)|w|^(-2) in dimension one, a conservative actual martingale
law with X'=V and that SINGLE state kernel, and a smooth compactly
supported independent product initial density for (X0,V0), such that,
for one fixed spatial level H above all initial positions, the first hit

    theta=inf{t>=0:X_t>=H}

has a nonzero SINGULAR NONATOMIC subprobability on a bounded strictly
positive time interval. The paths carrying it have velocity in a fixed
compact positive interval up to the hit, so the crossing is uniformly
transverse. The velocity has zero symmetric-truncation drift, no
continuous martingale part, and the full original stable bounds

    lambda |w|^(-2)<=K(t,x,v,v+w)<=Lambda |w|^(-2).

This is sigma=1, or s=1/2 in the authoritative problem's notation.
Activity at arbitrarily small marks is retained.

Exact supporting interfaces, read in full:

* SEC, `trace_smooth_shell_endpoint_cone_carrier.md`,
  `368f441dc47a034c7d94047e6997b9e4fa907087`; audit
  `coupling_audit_smooth_shell_endpoint_carrier.md`,
  `f7112a112e5ebadda75593744510d6aec81b0f14`.
* RCG, `coupling_reciprocal_clock_generator.md`,
  `eb05e2790378d92ae58269a5194d84d2825a52e3`; audit
  `trace_audit_reciprocal_clock_generator.md`,
  `e8948da6ba2fcab9999a90da7067d5244d3cf29e`.
* HME, `root_mobius_shell_equivalence.md`,
  `ac020a10563ad91c381e9dd4d28de9ecc72fdbb2`; audit
  `coupling_audit_mobius_shell_equivalence.md`,
  `5db9b548acc6de5655a73bd2cde68848bec4abff`.
* Original stable projection concentration PTC,
  `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
  `b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
* Stable controlled-law compactness in OLU3,
  `binary_original_law_spatial_tag_upgrade.md`,
  `dff516979027fa63cb85d0d789f7e5fd17514f06`.

The global single-kernel continuation is proved below; it is not
inferred from arbitrary post-exit pasting.

## SHT2. Smooth focal row and a product initial source

Fix a compact reciprocal cone K=(r_-,r_+) inside (0,infinity) and
a compact inner interval K0. The original live velocity cone is
J=(1/r_+,1/r_-); choose J0 so 1/J0 lies in K0.

Choose a short fixed clock horizon H>0. For the SEC row at sigma=1,

    a(s,y,r,z)=a0+epsilon sum_j
                  cos(n_j y+m_j(s)r)rho(M_j z),

choose the fixed odd B large enough for SEC and HME, then choose
N0 sufficiently large for HME. Here n_j=N0 B^j, M_j=sqrt(n_j), and
all sawtooth clocks focus at s=H. SEC gives a COMMON real
Lebesgue-null carrier A_H for Y_H, for every earlier starting clock
position and every initial (Y,R).

Take X0 with a smooth density supported strictly inside (0,H/2),
and V0 independently with a smooth density supported inside J0.
For each sample (x0,v0), start the new kinetic law at s0=x0 with

    Y_(s0)=0,       R_(s0)=1/v0,       Y'=R.

The well-posed SEC law supplies a measurable family for this mixture.
The initial physical phase law is genuinely the stated independent
product; its reciprocal description uses a random starting clock.

The stable maximal estimate, after making H small once, gives

    P(R_s stays in K for s0<=s<=H | x0,v0)>=1/2          (SHT2.1)

uniformly on the compact initial product. SEC gives P(Y_H in A_H)=1.

Apply corrected HME through the cone exit, INCLUDING the exit jump,
and use unchanged intensity afterwards. Its conditional expectation
given the initial variables is one. The resulting Q has the SAME
initial product and is equivalent to P on the fixed horizon.
Before exit its reciprocal generator is exactly PV(aM), where

    aM(s,y,r,z)=[a(s,y,r,z)+a(s,y,r,phi_r(z))]/2,
    phi_r(z)=-r z/(r+2z).

For E={R stays in K through H}, Q(E)>0 and Q(Y_H in A_H)=1.
Quantitatively HME gives E_P|Z_H-1|<=sqrt(exp(DH)-1).
Increasing M1 makes this at most 1/4, so Q(E)>=1/4 uniformly
over the initial box. No stable compensator is asserted under
conditioning on the future event E.

The measure Q(Y_H in du,E) is nonatomic. Under P, for each initial
point and s0<=H/2, original PTC gives no atom in Y_H at any real
value, since the age is at least H/2. Mixture, equivalence, and
restriction to E each preserve this property. The positive
null-supported measure is thus singular NONATOMIC.

## SHT3. The inverse-clock stopped physical law

Let sigma_K be the first reciprocal-cone exit and
sigma_*=sigma_K wedge H. Until the stop, Y is strictly increasing
with derivative in [r_-,r_+]. Its inverse clock gives, for
0<=t<=theta_*:=Y_(sigma_*),

    X_t=s(t),       V_t=1/R_(s(t)),

retaining the actual exit jump. A jump exactly to R=0 has probability
zero because its mark compensator is absolutely continuous.
The reciprocal at the retained exit is therefore well defined
almost surely; localization handles tests near the cone boundary.

RCG and the PV drift paid in HME give X'=V and the even row

    k_live(t,x,v,w)
       =v^3 aM(x,t,1/v,1/(v+w)-1/v).                    (SHT3.1)

This is Borel in the ORIGINAL state (t,x,v). Its bounds on J are
fixed and strictly positive. All receiving marks, including cone
exits, remain. At w=+-v use the paired baseline value.

On E, sigma_*=H and

    theta_*=Y_H in A_H,
    r_- H/2<=theta_*<=r_+ H.                            (SHT3.2)

The position starts below H and is strictly increasing before
theta_*, so this is its FIRST hit of H. The stopped prefix
already carries the positive singular nonatomic component.

## SHT4. One globally bounded Borel even row

Choose a smooth 0<=chi<=1 equal to one on a neighborhood of the
closed live cone, with compact support in a larger positive
interval J1. Choose smooth g>0 bounded above and below, equal
to v^3 on that same neighborhood. On all original states define

    k(t,x,v,w)=g(v){a0+(epsilon chi(v)/2) sum_j
       cos(n_j t+m_j(x)/v)
       [rho(M_j z_(1/v)(w))+rho(M_j z_(1/v)(-w))]},       (SHT4.1)

where z_(1/v)(w)=1/(v+w)-1/v. Define the perturbation to be zero
where chi=0 before division by v. At a reciprocal pole set its
rho term to zero: its argument then lies outside every compact
small-mark support, so this is the continuous extension.

Each transformed argument belongs to at most one shell. Their
averaged total amplitude is at most one. Consequently

    inf g(a0-epsilon)<=k<=sup g(a0+epsilon),             (SHT4.2)

and k is literally w-even. It equals (SHT3.1) on the live cone.

For every compact smooth test f(x,v), A f is bounded and continuous
in (t,x,v) outside the countable union of spatial planes

    D={x=H+l tau_j:j>=1,l in Z}.                        (SHT4.3)

Each finite shell head is continuous away from its clock resets.
On supp chi, a fine transformed shell has
c/M_j<=|w|<=C/M_j uniformly in v. ORIGINAL evenness therefore pays

    sup_state |L_(tail j>J)f|
       <=C ||partial_vv f||_infinity sum_(j>J) M_j^(-1) ->0. (SHT4.4)

The baseline g(v) times the Cauchy generator and the transport term
are continuous. This proves the generator assertion without any
high-frequency coefficient derivative or velocity-boundary jump.

## SHT5. Conservative global continuation of the exact prefix

Fix T_phys>r_+ H, let lambda0=inf g(a0-epsilon), and put

    k_n=lambda0+1_(|w|>delta_n)(k-lambda0),
    delta_n decreasing to zero.                       (SHT5.1)

Each k_n has the SAME stable bounds and an additive lambda0-Cauchy
baseline plus nonnegative proposals of finite total rate. A
deterministic dominating rate follows from the upper bound and
delta_n. Borel state-dependent thinning constructs an exact
conservative law from every starting state and time, measurably
in that initial data. Between finitely many proposals use the
independent additive kinetic Cauchy path. No phase continuity
of k_n is needed for this finite-proposal construction.

For each n, first sample the EXACT stopped prefix from SHT3,
retaining its whole stopped path, theta_* and E. At theta_*,
continue with a fresh k_n law from the actual exit state.
This is legitimate by the measurable finite-proposal construction.
Call the full law P_n. Its row is k before theta_* and k_n
afterwards. The entire process has the same stable bounds,
zero symmetric drift and no continuous velocity martingale;
its initial law is the same compact smooth product.

For each compact smooth f, centered second differences give

    sup_state |(A_n-A)f|<=C_f delta_n.                  (SHT5.2)

The full P_n martingale problem thus has drift A f plus an adapted
error uniformly bounded by C_f delta_n, regardless of the regime.
Although P_n was pasted, the limiting row will be the SINGLE k.

Uniform stable maximal tails and stopping-time increment bounds
give compact containment and Aldous tightness of V, and tightness
of X as its continuous transport integral. OLU3's joint control-
measure compactness identifies a preliminary limit as a conservative
predictable stable law with the same bounds and kinetic identity,
before its state row is identified. Original PTC consequently gives
zero time occupation of V=0.

The set D has zero occupation in that limit. For any sample
absolutely continuous position path and fixed level c, its
derivative is zero at almost every time in {X_t=c}. Thus

    integral 1_(X_t=c)dt<=integral 1_(V_t=0)dt=0         (SHT5.3)

almost surely. The last equality follows from velocity PTC and
Fubini at positive deterministic times; countability handles D.
No phase density or spatial occupation density is assumed.

In a Skorokhod representation, X converges uniformly and V at
almost every time. Boundedness and continuity of A f off D,
together with (SHT5.2), pass the integrated generator. Bounded
continuous past cylinder tests pass its martingale identity.
Localization and a countable separating smooth test family give
an actual conservative martingale law P_* for the ONE k on the
whole horizon. No uniqueness or automatic reentry rule is assumed.

The same finite-proposal continuations are defined for all physical
times. Taking the diagonal compactness limit on increasing finite
horizons gives one conservative law on [0,infinity) with this same
kernel and carried prefix. Uniform finite-horizon stable bounds
exclude finite-time explosion; no new kernel or initial law is
chosen when the horizon increases.

## SHT6. The carried prefix preserves the singular first-hit component

Retain the stopped prefix, theta_* and 1_E as auxiliary coordinates
during this compactness passage. Their joint distribution is FIXED
for every n. They are bookkeeping variables and are not revealed
to the filtration used in the martingale identities.

Every full X^n agrees with its carried continuous stopped position
path through theta_*. Uniform convergence of these position paths
and convergence of theta_* preserve this agreement. For example,
the bounded distance integrated over [0,theta_*] is zero before
passage and remains zero; continuity gives pointwise agreement
throughout that interval.

On E the carried prefix is strictly below H before theta_* and
equals H there. Equality of the continuous position prefixes gives
equality of their velocity derivatives almost everywhere before
theta_*; cadlag versions then agree at every strictly earlier time.
Thus the same uniformly positive prehit velocity cone is retained.
The first level hit is predictable: announce it by the first hits
of H-1/m, for sufficiently large m. Its continuous-position
hitting time cannot carry a velocity jump, since the actual jump
compensator has a dt density. This follows first for marks larger
than 1/l and then by a countable union over l. The velocity at the
hit therefore equals its positive left limit as well.

The full limiting path first hits H at theta_* on E. Consequently
the fixed positive measure

    mu_sing(B)=Q(Y_H in B,E)

is dominated by Law_(P_*)(theta). SHT2--3 prove that it has positive
mass, is nonatomic, and is supported on A_H in the strictly positive
bounded interval (SHT3.2). This proves SHT1.

No continuity theorem for a general hitting-time functional under
weak convergence has been used. The exact prefix and its hit flag
are carried, while the martingale problem is passed in the natural
physical filtration without revealing future bookkeeping data.

## SHT7. Research consequence and exact limitations

Full original stable activity, one Borel state kernel, a smooth
independent phase-product initial density, and a uniformly
transverse stationary spatial line do NOT force an AC hitting-time
law. This is a stronger actual-law obstruction than the inherited
finite-activity Cantor countertest.

It supplies no immutable spatial tag, two segregated actual
populations, vanishing-energy sharp field, or bounded classical
solution violating the requested estimate. The singular measure
is a stopping-time trace, not ordinary spatial occupation.
The observed line is not a second actual stable population.

A product INITIAL law is also not automatically FSR's exact
random first-receiver birth with its retained tag history.
The original two-population crossing/current obligation can still
use those additional inputs. No independent-pair crossing claim
or full tagged RCD counterexample is made. The exact unrestricted
classical Holder target remains open.
