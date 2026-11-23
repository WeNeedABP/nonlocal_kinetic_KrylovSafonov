# PSM36 — A purely singular planar kinetic occupation can have positive quadratic production

21 November 2026 UTC. Author: `/root/height_particles`.
**Exact auxiliary construction; independent audit requested.**

There is a bounded true martingale velocity V, with one symmetric jump,
and its literal continuous kinetic position X'=V, such that the ENTIRE
spacetime occupation is singular. All bounded velocity-moment currents
are normal and have sources bounded by that same occupation. The mass
and momentum currents have zero divergence, but the quadratic current
has a nonzero positive source on a positive-mass part of the occupation.

Consequently an ordinary quadratic chain rule does not follow even for
a time-oriented, purely singular planar normal current. The example
has finite atomic jump marks, no stable density, and no stable lower
floor. Its quadratic source vanishes on the post-jump population. It
does not refute a theorem using full stable receiving activity, or a
uniform positive quadratic source at every occupation state.

## 1. An explicit Borel birth-speed function

Let

    C_0={sum_(n>=1) a_n 4^(-n): a_n in {0,1}},
    C_1={sum_(n>=1) b_n 4^(-n): b_n in {0,2}},
    E=C_0 times C_1.                                    (P1)

Each coordinate Cantor set has Lebesgue measure zero. At level n the
product is covered by 4^n rectangles of diameter at most C4^(-n),
so H^1(E)<infinity. The sum projection (c,d)->c+d maps E onto [0,1],
because its base-4 digits range over all four values 0,1,2,3. Thus
H^1(E)>0 as well.

The set E is purely 1-unrectifiable. Indeed, on any arclength
parameterized rectifiable curve, the one-dimensional area formula
shows that the subset whose first coordinate belongs to C_0 has
zero integral of the absolute first-coordinate derivative. The same
holds for C_1 and the second derivative. On the intersection with E
both derivatives therefore vanish almost everywhere, whereas the
arclength derivative has norm one. This proves zero H^1 intersection
with every rectifiable curve.

For tau in [0,1], choose a Borel base-4 expansion

    tau=sum d_n(tau)4^(-n),      d_n in {0,1,2,3},

with a fixed convention at the countably many ambiguous numbers.
Split each digit uniquely as d_n=a_n+b_n, with a_n in {0,1} and
b_n in {0,2}, and let c(tau),d(tau) be the two corresponding series.
Thus c(tau)+d(tau)=tau and (c(tau),d(tau)) belongs to E. Put

    f(tau)=2+c(tau)-d(tau),
    u(tau)=1/f(tau).                                   (P2)

These are deterministic Borel functions and

    4/3<=f<=7/3,             3/7<=u<=3/4.              (P3)

Consider the compact parameter set

    E'={(1/f,tau/f): tau=c+d, f=2+c-d, (c,d) in E}.      (P4)

The first map (c,d)->(tau,f) is invertible affine. On the indicated
compact rectangle the projective map (tau,f)->(1/f,tau/f) is a
smooth bi-Lipschitz bijection onto its image; its inverse is
f=1/u, tau=z/u, with u bounded away from zero. Hence E' is compact,
has finite H^1 measure, and is purely 1-unrectifiable. These properties
follow by applying the Lipschitz maps in both directions to rectifiable
curves and to their Hausdorff measures.

## 2. The precise external projection input

Use the Besicovitch projection theorem in the following form:
a planar purely 1-unrectifiable set of finite H^1 measure has
Lebesgue-null linear projections in almost every direction.
The exact statement was checked in the primary research paper
T. Tao, *A quantitative version of the Besicovitch projection theorem
via multiscale analysis*, arXiv:0706.2646v2, Theorem 1.6 on printed
page 2, with the spherical/Hausdorff comparison stated on page 1.
The paper proves a quantitative strengthening. This note uses only
the stated classical qualitative theorem, with attribution.

Apply it to E'. On each bounded time interval the direction of the
linear functional (u,z)->t u-z varies smoothly with t and has
nonvanishing angular derivative. Therefore for Lebesgue-almost every
physical time t,

    {t u-z:(u,z) in E'} has Lebesgue measure zero.       (P5)

The same is true of its negative. This use of almost every direction
is legitimate for the one-parameter physical times; it is not an
assertion about one exceptional fixed projection.

For later measurability, on a finite strip 0<=t<=T define the compact
sets

    N_+={(t,t u-z): (u,z) in E', 0<=z/u<=min(t,1)},
    N_-={(t,-t u+z): (u,z) in E', 0<=z/u<=min(t,1)}.    (P6)

They are continuous images of compact sets. By P5 and Fubini both
have planar Lebesgue measure zero. Thus

    N=N_+ union N_- union ([0,T] times {0})             (P7)

is one fixed compact spacetime null set.

## 3. One actual symmetric martingale birth

Fix q>0 and T>1. Let S be exponential with parameter q, and let
Zeta be an independent fair sign. Start at X_0=V_0=0. If S<1,
make the single jump

    V_S=Zeta u(S),

and retain that velocity forever. If S>=1, make no jump. Explicitly,

    V_t=Zeta u(S) 1_(S<1, S<=t),
    X_t=Zeta u(S)(t-S)_+ 1_(S<1).                     (P8)

Use the filtration that reveals the birth and its sign only when they
occur. Then V is adapted, cadlag, bounded by 3/4, and is a true
martingale: the conditional mean of its only jump is zero. Its jump
compensator in the original increment variable is

    q 1_(t<1)1_(not yet born at t-)
          [delta_(u(t))+delta_(-u(t))](dw)/2 dt.        (P9)

This is even and has zero symmetric-truncation drift, and there is no
continuous velocity martingale part. The construction does not reveal
a future random clock to choose a control: u(t) is a fixed deterministic
Borel function, evaluated at the actual birth time.

The position in P8 is continuous and Lipschitz and satisfies X'=V
in ordinary physical time. No quotient coordinate or changed
transport coefficient is used.

For each born path with S=s<1, (u(s),s u(s)) belongs to E', so P6
contains its spacetime position at every t>=s. The un-born path lies
on the last line in P7. Hence the entire spatial-time occupation

    rho(dt,dx)=dt P(X_t in dx)                        (P10)

is carried by N. In particular rho is purely singular, with no
absolutely continuous component, and has mass T.

## 4. Every moment current and its exact actual source

For any bounded function psi on the fixed velocity range define

    J_psi(dt,dx)=dt E[psi(V_t)(1,V_t)delta_(X_t)(dx)].  (P11)

These are finite vector measures. Testing along the actual free
flights and retaining the single birth gives, on the open strip,

    Div J_psi=S_psi,
    S_psi=q e^(-qt)1_(0<t<1)
       [(psi(u(t))+psi(-u(t)))/2-psi(0)] dt delta_0(dx). (P12)

The sign follows equivalently from
integral J_psi.grad phi+integral phi dS_psi=0 for compactly supported
smooth phi. All time faces are absent only because those tests have
compact support in the open strip. On a closed strip the usual true
initial and terminal moment measures must be included.

The waiting occupation on x=0 is

    rho_0=e^(-q min(t,1))dt delta_0(dx).               (P13)

No born path returns to x=0 at a positive age, because u is bounded
away from zero. Thus rho restricted to that line is precisely rho_0.
For bounded psi, P12 implies the measure bound

    |S_psi|<=2q ||psi||_infinity rho.                 (P14)

In particular every J_psi is a normal current. Polynomials below
are bounded on the actual velocity range and can also be extended
smoothly and boundedly outside it if desired.

Write rho,j,p,m_3 for the spacetime moment measures of 1,V,V^2,V^3.
The choices psi=1,v,v^2 in P12 give exactly

    J_0=(rho,j),       Div J_0=0,
    J_1=(j,p),         Div J_1=0,
    J_2=(p,m_3),       Div J_2=S_2,
    S_2=q e^(-qt)u(t)^2 1_(0<t<1)dt delta_0(dx)>0.    (P15)

Moreover

    q(3/7)^2 rho_0|_(0,1)
          <=S_2<=q(3/4)^2 rho_0|_(0,1)<=C rho.        (P16)

Every convex psi has nonnegative S_psi. Thus the positive quadratic
production is an actual convex martingale production, not an
artificial signed correction of moment equations.

## 5. The whole occupation is monokinetic, and the chain rule fails

The positive symmetric matrix measure

    M=[[rho,j],[j,p]]
      =dt E[(1,V_t) tensor (1,V_t)delta_(X_t)]        (P17)

has row divergence zero by P15. It has the same null sets as rho,
since V is bounded and its (0,0) entry is rho. Since rho is purely
singular, De Philippis--Rindler Corollary 1.13 implies rank one for
its density matrix at rho-almost every point. Equivalently, if
nu_(t,x) is the conditional velocity distribution, then

    integral v^2 dnu - (integral v dnu)^2=0.

Thus there is a bounded Borel b(t,x) with

    nu_(t,x)=delta_(b(t,x)) for rho-almost every (t,x). (P18)

This is precisely the verified moment-matrix argument of PSH/MSR;
here its bounded-current hypotheses hold directly even though the
atomic mark law does not satisfy MSR's stable-density formulation.
The primary Corollary 1.13 and its measure-divergence scope were
independently inspected in arXiv:1601.06543v2, printed page 5.

Consequently, as measures on the entire strip,

    J_1=b J_0,       J_2=b^2 J_0,
    Div J_0=Div(b J_0)=0,
    Div(b^2 J_0)=S_2>0,        S_2<<rho.              (P19)

On the waiting line b=0 rho-almost everywhere. Therefore this is
also a source supported where the ordinary occupation value of b
is zero. Its boundary contribution is not obtained by substituting
that Borel value into a classical chain formula.

All the currents in P19 are purely singular. The outgoing quadratic
current is a superposition of singular free-flight curves whose
birth boundaries carry S_2. There is no absolutely continuous
variance current whose trace could be blamed for the defect. This
is the advertised singular-to-singular replacement of the mechanism
in the earlier VSF finite-reset example.

## 6. What the example rules out, and what it leaves untouched

The following inference is false: a planar current J=(rho,b rho)
with positive time orientation, purely singular rho, bounded Borel b,
and both Div J and Div(bJ) bounded measures dominated by rho must
obey the classical quadratic chain rule. P19 gives the stronger
zero-divergence counterexample, with a genuine bounded martingale
kinetic realization and all higher moment source identities.

The example does not have an absolutely continuous mark kernel,
and its activity stops after its first jump. It therefore satisfies
neither original stable comparability bound. Its positive quadratic
production is on a nonzero part of rho, not uniformly on all of rho.
It does not settle a theorem retaining original diffuse receiving
marks and positive infinite activity at every state.

In particular, proving the desired native singular-part exclusion
still requires an original-row property absent here. Planarity,
pure singularity, mass/momentum conservation, source domination,
and abstract normal-current decomposition do not supply it alone.

## 7. Exact provenance and primary-source checks

This construction arose from root's request to test the ENTIRELY
singular case after recovering the older mixed singular/AC trace
example. The projective Cantor encoding of an ordinary-time
symmetric martingale birth is the new calculation here.

Historical sources read completely for comparison:

* MSR30 v2, `research/2026-11-18-afternoon-continuation/notes/scalar_singular_spatial_time_affine_velocity_support.md`,
  `c73d1479cb398b7fe8df555833008096a61c56a4`, and its audit
  `32ad1c77041774aabe38559adc0d0198ebae6c36`.
* VSF, `research/2026-10-28-window/weighted_variance_singular_flux_probe.md`,
  `bff03d0a61fee5a60651651dcf960dbbc6482cf9`: positive singular
  quadratic source balanced by an AC variance-flux trace.
* RSN, `research/2026-11-02-evening/entropy_repeated_transverse_source_singular_network.md`,
  `e85dea10ae3a6dd1c2cbff40ea3ad3c2d25d2b1b`: repeated singular
  source emission using planned non-martingale velocity changes.
* CIS32, `research/2026-11-19-morning-continuation/notes/alternative_common_transverse_injection_singular_flow.md`,
  `92e89e78aaab82ff928c4a5a5fa19e8748f537f7`: one common Borel
  rounding semiflow, not a martingale velocity.
* FCS, `research/2026-11-01-window/carrier_packing_free_crossing_source_singularity.md`,
  `338b3a8185c85e12d87bade876a0c2b6e8f22cb9`: singular free
  martingale beams without a positive birth source.
* FMR, `research/2026-11-01-window/lower_activity_forced_monokinetic_rank_calibration.md`,
  `804224d5c5c09f9428dbd864f43f13afaac18645`: a synthetic stable
  rank equation explicitly lacking the actual continuous-rank law.

Primary texts inspected at the relevant full statements:

* T. Tao, arXiv:0706.2646v2,
  <https://arxiv.org/pdf/0706.2646>, Theorem 1.6, printed page 2;
  Example 1.8 and Proposition 1.16 also corroborate the Cantor input.
* G. De Philippis and F. Rindler, arXiv:1601.06543v2,
  <https://arxiv.org/pdf/1601.06543>, Corollary 1.13, printed page 5.
* S. Bianchini and N. Gusev, arXiv:1408.2932v1,
  <https://arxiv.org/pdf/1408.2932>, Theorem 7.1, printed page 37:
  its chain-rule hypothesis concerns a bounded vector field and a
  bounded nonzero density yielding a divergence-free field, not the
  singular measure current in P19. No application of that theorem
  to P19 is made.
* P. Bonicatto and N. Gusev, arXiv:1912.10936v2,
  <https://arxiv.org/pdf/1912.10936>, Main Theorem, printed page 2:
  a planar normal measure has a simple-curve decomposition with mass
  and boundary equality. That statement does not assert the Borel
  density chain rule falsified by P19.

Fixed authorized research window: 2026-11-21 07:31:32--17:31:32 UTC.
