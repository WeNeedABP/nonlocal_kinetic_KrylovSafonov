# Old product fibers: local moment ellipticity and spatial label rigidity

Date: 2026-11-15 UTC. Author: /root/spatial_trace.
Abbreviation: **OPF**, version 1.
Status: written auxiliary proof; independent audit requested.
The unrestricted classical Hölder target remains unresolved.

This note strengthens the RFD check on the SAME RVP law. On a genuine
old-source strip its spatial density is bounded above and below on every
compact spatial interval, and its exact Gaussian-weighted velocity moment
matrix has a uniform positive lower bound there. More strongly, a direct
overlap argument in the initial velocity variable excludes every
nontrivial immutable bit readable from physical position throughout that
strip. This second proof does not differentiate a spatial decoder and
does not invoke an adjoint regularity theorem.

The result concerns RVP's particular periodic path embedding, with an
initial velocity independent of the entire inherited path. It does not
supply that representation, its conditional moments, or a field trace for
the native sharp-failure family.

## 1. Fixed law, source range and exact branch formulas

Use the exact RVP law and notation. Let P>0 be its period, T its common
terminal clock, h(t)=T-t, and let a cohort be born at s. Set h_s=T-s and
a=t-s=h_s-h(t). The entire inherited real path Y, with U=Y_0 in [0,P),
is independent of the initial velocity V_* with density r.

For the moment estimates assume

    r is a bounded probability density;
    inf_{|v|<=R} r(v)>0 for every finite R.                 (OPF1)

The Student receivers used in RVP satisfy OPF1. No initial velocity
moment and no logarithmic-gradient bound are needed below.

Let birth times belong to a fixed compact interval [s_-,s_+], and choose
a nonempty open observation interval J=(t_0,t_1) satisfying

    s_+ + delta <= t_0 < t_1 < T,       delta>0,
    t_1-s_- <= (T-t_1)/2.                                 (OPF2)

In particular, for every relevant s and t,

    delta <= a <= h/2,      0<h_min<=h<=h_max<infinity.      (OPF3)

The equality at the last endpoint is harmless. Throughout the OPEN
interval, a/h is strictly smaller than its endpoint maximum unless
the interval is empty.

Conditional on s and the entire inherited path, put

    Y_t^o=Y_{q_s(t)},       q_s(t)=integral_s^t h(u)^sigma du,
    A_t=integral_s^t h(u)^(-1)dY_{q_s(u)},
    B_t=Y_t^o-h A_t,
    K(v)=-floor((U-h_s v)/P).

Then, with v=V_*,

    V_t=v+A_t,              X_t=B_t+P K(v)-h v.             (OPF4)

These are RVP7 exactly. For K=k the initial velocity interval is

    I_k=((U+(k-1)P)/h_s,(U+kP)/h_s].                       (OPF5)

For fixed x the possible velocities are indexed by consecutive integers:

    v_{*,k}=(B_t+Pk-x)/h,
    v_{t,k}=(Y_t^o+Pk-x)/h,
    -1<C_x+(a/h)k<=0,
    C_x=[h_s(B_t-x)/h-U]/P.                               (OPF6)

The integer interval has length h/a>=2. It contains at least two
consecutive integers and at most h/a+1 integers. Its half-open endpoint
convention makes these statements valid also when h/a is an integer.

The exact path-conditioned spatial density and weighted moment density
are therefore

    p_{s,Y}(t,x)=(1/h) sum_{k admissible} r(v_{*,k}),

    M_{s,Y}(t,x)=(1/h) sum_{k admissible}
        r(v_{*,k}) exp(-v_{t,k}^2)
        (1,v_{t,k}) tensor (1,v_{t,k}).                     (OPF7)

No future-dependent choice of a law is made by this disintegration.
The velocity shift K was fixed at birth.

## 2. Uniform upper spatial density and a bounded-path event

The branch count gives the pointwise deterministic bound

    p_{s,Y}(t,x)
       <= ||r||_infinity (1/a+1/h)
       <= C_p:=||r||_infinity(delta^(-1)+h_min^(-1)).        (OPF8)

This is an upper bound on the actual conditional density, before any
path averaging. It is uniform in x, s and the inherited path.

The upper stable row bound and its zero symmetric-truncation drift give
RLO5, including its no-first-moment scope:

    P(sup_{0<=u<=L}|Y_u-U|>R) <= C L R^(-sigma).            (OPF9)

Here L can be fixed to contain every q_s(t) in OPF2. For example,
L=(T-s_-)^sigma(t_1-s_-) is sufficient. Choose a finite R, depending only
on L, sigma and the fixed row upper bound, so that the event

    E_R={sup_{0<=u<=L}|Y_u-U|<=R}

has probability at least 1/2. This is a bounded-path event of the
unchanged inherited law, not a path restriction defining a new law.

For clarity, the stochastic integral in OPF4 is bounded on E_R without
assuming bounded variation of Y. Deterministic integration by parts gives

    A_t=(Y_t^o-U)/h(t)
            - integral_s^t (Y_{q_s(u)}-U) h(u)^(-2) du.

Thus

    |A_t| <= 2R/h_min on E_R.                              (OPF10)

Also |Y_t^o|<=P+R and
|B_t|<=P+R+2h_max R/h_min there.

Fix a spatial interval |x|<=X_0. Formula OPF6, a>=delta and the preceding
bounds give a finite K_0 such that every admissible integer satisfies
|k|<=K_0 on E_R, uniformly in s,t,x. One explicit admissible choice is

    K_0 = 1 + (h_max/delta)
          {1 + [h_s,max(B_0+X_0)/h_min + P]/P},

where B_0=P+R+2h_max R/h_min and h_s,max=T-s_-.
Consequently there are finite V_0,V_1, with the same allowed dependence,
such that

    |v_{*,k}|<=V_0,             |v_{t,k}|<=V_1             (OPF11)

for every branch on E_R and |x|<=X_0. The constants need not be sharp.

## 3. Local uniform moment ellipticity

For two adjacent admissible indices k,k+1, write z_0=v_{t,k},
z_1=v_{t,k+1}. Their separation is

    z_1-z_0=P/h >= D_0:=P/h_max.                          (OPF12)

For every (b,c) in R^2, direct determinant/trace algebra gives

    (b+c z_0)^2+(b+c z_1)^2
       >= [D_0^2/(2+2V_1^2)](b^2+c^2),                 (OPF13)

whenever |z_j|<=V_1. Indeed the two-vector Gram matrix has determinant
(z_1-z_0)^2 and trace 2+z_0^2+z_1^2<=2+2V_1^2, so its smallest
eigenvalue is at least determinant/trace.

Let r_0=inf_{|v|<=V_0}r(v)>0. Equations OPF7, OPF11--13 imply on E_R

    M_{s,Y}(t,x) >= c_0 I_2,
    c_0=[r_0 exp(-V_1^2)/h_max]
                         D_0^2/(2+2V_1^2).               (OPF14)

Average over the ACTUAL inherited path law. Since P(E_R)>=1/2,

    M_s(t,x):=E M_{s,Y}(t,x) >= (c_0/2)I_2.             (OPF15)

The spatial density p_s=E p_{s,Y} obeys p_s<=C_p by OPF8. Moreover
M_{s,00}<=p_s, so p_s>=c_0/2 on |x|<=X_0.

Disintegrating the actual time-t law therefore gives

    A_s(t,x):=E[exp(-V_t^2)(1,V_t) tensor (1,V_t)
                             | X_t=x,S=s]
             =M_s(t,x)/p_s(t,x),

    kappa I_2 <= A_s(t,x) <= C I_2,
    kappa=c_0/(2C_p)>0,                                  (OPF16)

for almost every (t,x) in J times (-X_0,X_0). The upper bound is
universal because exp(-v^2)(1+v^2) is bounded.

All constants depend only on the specified strip, spatial box, period,
the receiver profile through OPF1, and the inherited stable upper-bound
parameters. There is no dependence on a Hölder modulus of the row, a
conditional velocity density, or a moment of V_*.

A finite positive mixture of cohorts supported in [s_-,s_+] satisfies
the SAME conclusions after division by its total mass: OPF8 and OPF15
hold before mixing in s, so the actual spatial posterior over birth times
causes no loss. In particular this is an ordinary positive-age statement,
not a literal birth-face statement.

A bounded positive endpoint ground g(V_t), with a positive minimum on
each compact velocity interval, may be inserted throughout OPF7. The
density upper bound acquires ||g||_infinity, and the lower matrix bound
acquires inf_{|v|<=V_1}g(v)>0. Thus the same local conclusion holds for
the associated weighted occupation. An arbitrary path multiplier with
fixed positive lower and finite upper bounds is also harmless.
No uniform constants are claimed for unrestricted nonnegative weights.

### Relation to the older adjoint bridge

For the unweighted conservative law, the bounded smooth velocity tests
exp(-v^2) and v exp(-v^2) have bounded full original generator, by the
actual increment-even stable upper bound. Thus the exact current equations
used in CAO5 are available on J, which contains no new births. OPF16
verifies CAO's OPEN-region moment premise for this particular law.

Consequently CAO alone excludes two nontrivial mutually singular conserved
spatial colors on any connected box that receives mass from both. The
next section proves a stronger version directly from OPF4, and so does
not need to import CAO or its elliptic-adjoint theorem for label rigidity.

## 4. A measurable sliding-overlap lemma

Let A and Q be nonempty bounded open intervals, and let F be a bounded
measurable real function on R. Suppose

    F(v+q)=F(v) for Lebesgue-a.e. (v,q) in A times Q.       (OPF17)

Then F is constant almost everywhere on A AND on A+Q.

Proof. By Fubini, for almost every v in A, F equals the single value
F(v) almost everywhere on v+Q. If two such v,w have
|v-w|<length(Q), these two image intervals overlap in a set of positive
measure, so F(v)=F(w). A chain of overlapping subintervals of A of length
smaller than length(Q) shows that this value is the same for almost every
v in all of A. Applying Fubini once more, the integral of
1_{F!=constant} against 1_A*1_Q is zero. That convolution is strictly
positive on A+Q, proving the second claim. This argument needs neither
continuity nor a distributional derivative of F.

## 5. Direct exclusion of every spatially readable immutable bit

The following assertion uses only the path representation OPF4 and
independence/positivity of the initial velocity density. It does not use
the kinetic generator, OPF9, a moment assumption, or a derivative trace.

Let I be a {0,1}-valued random variable on the joint probability space,
constant in t. Suppose there is ONE Borel function theta(t,x) such that

    I=theta(t,X_t) for dt times P-almost every (t,omega)
                                                 on J.  (OPF18)

Then I is almost surely constant.

This remains true for a mixture of the stated birth times. It is even
unnecessary to assume that I is measurable at birth; OPF18 itself is
enough. The stronger claim is safe because the proof is purely about
the joint distribution of the displayed paths.

### Step 1: condition on the path without changing the experiment

Condition on s and the entire inherited path Y. Since V_* is independent
with density r>0 almost everywhere, the conditional underlying variable
v ranges over all of R up to Lebesgue null sets. OPF18 implies that I is
a function F_{s,Y}(v) for almost every (s,Y,v), and

    F_{s,Y}(v)=theta(t,B_t+P K(v)-h(t)v)
                        for a.e. (t,v) in J times R.       (OPF19)

To justify this even if I has extra randomness, condition first on
(s,Y,V_*). Its conditional variance must vanish because the right side
of OPF18 is deterministic under that conditioning. Its conditional
expectation is then the required F_{s,Y}. Fix one path/cohort pair for
which OPF19 holds, and suppress its subscripts.

### Step 2: exact common-output branch shifts

Put

    D=P/h_s,        b=U/h_s,
    q(t)=P/h(t)=D+e(t),       e(t)=D(t-s)/h(t).

The map t -> q(t) is strictly increasing and bi-Lipschitz on J.
Let e_-=e(t_0), e_+=e(t_1). Then

    0<e_-<e_+<=D/2,       e_-+e_+<D.                     (OPF20)

For every integer k define the fixed interval

    A_k=(b+(k-1)D, b+kD-e_+).

For v in A_k and t in J, OPF5 gives K(v)=k and
K(v+q(t))=k+1. Therefore OPF4 gives exactly

    X_t(v+q(t))=B_t+P(k+1)-h(t)[v+P/h(t)]
              =B_t+Pk-h(t)v=X_t(v).                      (OPF21)

Null sets in OPF19 may be transported by each fixed affine shift in v.
Fubini, followed by the smooth change of variable t -> q(t), yields

    F(v+q)=F(v) for a.e. (v,q) in
             A_k times (D+e_-,D+e_+).                    (OPF22)

The sliding-overlap lemma shows that F is constant on A_k and on

    A_k+(D+e_-,D+e_+)
                  =(b+kD+e_-, b+(k+1)D).                (OPF23)

The interval on the right overlaps A_{k+1} in positive length because
e_-+e_+<D. Hence the constants for successive k coincide. These two
families cover R up to endpoints, again by OPF20. Thus F is constant
Lebesgue-almost everywhere on all of R.

### Step 3: the path-dependent constants must also coincide

We have shown I=c(s,Y), independently of v, for almost every conditioned
path/cohort. At every t in J, the branch interval in OPF6 contains at
least two integers, so OPF7 and positivity of r give

    p_{s,Y}(t,x)>0 for Lebesgue-a.e. x                             (OPF24)

(and for every x under the positive version in OPF1). Equation OPF19
therefore implies theta(t,x)=c(s,Y) for Lebesgue-a.e. (t,x) in J times R.
Because theta is the SAME deterministic function for all path/cohort
pairs, all these constants agree. For example, integrate theta against
one fixed probability density on a finite spacetime rectangle in
J times R: that integral equals c(s,Y) for almost every (s,Y).

This proves the assertion. No spatial derivative was substituted into
an extended generator, and no posterior was replaced by a different
receiving law.

## 6. Scope, consequence and next mathematical action

RVP's ordinary outgoing null carrier and its obstruction to conditional
velocity absolute continuity remain unchanged. OPF proves that this SAME
model has local uniform weighted moment ellipticity and, independently,
cannot support a nontrivial immutable spatially readable bit on OPF2's
old-source strip. Thus its outgoing singularity is compatible with
strong physical-position communication.

Exact bit visibility is unchanged under any strictly positive finite
occupation reweighting, because the occupation null sets are unchanged.
The quantitative moment constants in Section 3 require the explicitly
stated bounds on the weight. A nonnegative weight that can vanish is
not covered by the exact visibility extension.

This is an auxiliary positive result for one specified path representation.
It is NOT a proof of a native FVC premise, an FST/OBV spatial derivative
trace, or the original Hölder target. Its usable new mechanism is a
continuum of exact common-output branch shifts at distinct physical
times. A single fixed-time fiber-dispersion estimate does not contain
that extra compatibility.

Next concrete test: seek an approximate, quantitatively paid version
of OPF22 for the SAME native path/field family, with the spatial output,
the initial source label and the physical-time dependence all retained.
An alternative is a native construction that supplies OPF16 on an OPEN
region meeting both colors, enabling the existing CAO bridge. Neither
transfer is asserted here.

## Exact sources and review boundary

- RVP: research/2026-11-14-continuation/notes/real_line_singular_carrier_persists_from_full_product_sources.md,
  Git blob 84fecb4a1221fbe7e15d40527bbe12e2fd4581a1.
- RFD: research/2026-11-14-continuation/notes/the_existing_singular_carrier_can_have_exact_velocity_fiber_dispersion.md,
  Git blob 01247222d44e74581368a4be0da26e4e6631f58d.
- RLO: research/2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md,
  Git blob 26b7c0f7d7e7a2b22dad4939a4993b34905bcac7.
- CAO: research/2026-10-28-window/conditional_covariance_adjoint_overlap.md,
  Git blob 8239f5ca07a37993f6f6de34bf1954e6c64848a8.
- CAO audit: research/2026-10-28-window/conditional_covariance_adjoint_overlap_audit.md,
  Git blob 495398ac3da46fd60e8386845cc7f0a296e8f7a8.

The RVP/RFD formulas and all of RLO, CAO and its audit were read. RLO's
older singular invariant-law input was not independently reconstructed
in this window. The present note only uses its already established
bounded-test martingale law and maximal estimate for Section 3;
Section 5 is entirely the displayed elementary fiber argument.

For CAO's external interface, Jung--Woo, arXiv:2408.16522v2, Section 1.1
equation (1.3), was reopened on 15 November 2026 and its same-ball
reverse Hölder estimate and doubled-ball condition were checked.
URL: https://arxiv.org/html/2408.16522v2
That theorem is not a dependency of the direct proof in Section 5.
