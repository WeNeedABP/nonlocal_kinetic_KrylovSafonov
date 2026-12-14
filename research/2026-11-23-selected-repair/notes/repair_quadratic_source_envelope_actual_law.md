# The quadratic source envelope has its own actual native source law

Date: 23 November 2026 UTC. Author: `/root/established_results`.
Identifier: **QSL37**.
Status: proved fixed-stage variational continuity, bounded-Euler and
actual raw-selector construction for the NEW quadratic source envelope.
No complete small-mark/current estimate or dual-price bound is claimed.

## 1. Exact sources and the objective that is actually optimized

Read QSE37, `potential_quadratic_source_envelope_relative_gap_and_current.md`,
exact Git blob `ffc8eb9089f566b50757e9585d72eb0c371b3139`, in full.
The linear-cap law CPL37, `repair_capped_price_actual_source_law_and_bounded_euler.md`,
exact `85772f26a5e0c1988dc2b70e5715fa7600918e92`, has the independent
root audit `9ea35ebab174bc08565946be300bc60db42ee76a`. CPL is preserved
unchanged. Its law is NOT declared to optimize the present objective.

Use the same native source conditions of VSL37, exact
`2e9f66627ea66e4c359768e9340fdaa44491b746`, with audit
`a82520906316c53dc24b79808e63cf842ae925ea`; and the same SLO35/RFL37
construction inputs stated and read in CPL. In particular SLO35 is
`4ffe43a1adbaaf37816e643bd8aa0240c35c258b`, audited at
`21e5fcde59d9c83bca164248e8b13dd51f7f8cb8`, and RFL37 is
`2f0a36352b2ee34a4eaaac2ff5a16298b63aa257`, audited at
`499dd302c3f638b0bd07a35ee587777856ead0ec`.

Fix a native classical stage, `v_i=u_i^alpha`, alpha>=2, with
`0<=v_i<=1`, `v_0 v_1=0`, and the original compact active supports.
The actual common, tag-blind physical row must satisfy the original
full-tail constraints

    A_q v_i>=-F(t)+delta_v J_(v_i)+rho_v B_i^chain,
    F(t)=alpha C_cap/H+eta, a<=q<=b, q(z,w)=q(z,-w).       (A1)

The background `a=3lambda/4`, enlarged upper box and strict original
reference are the same as VSL. At an inactive cap its constraint is
automatic, so only one scalar constraint may be active at a source.
No source tail, chain birth or true cap is changed below.

On a closed positive-age band use the actual deterministic Gaussian
K=K_Gamma with Gamma positive. Fix `0<p<=1/4`, `m=2/p`, k>0 and
`c=(k+1)/k`. For each original trial marginal mu define

    Q_k(v_0,v_1;mu)=c sum_i inf_(s_i>=0)
         {N_p(s_i;mu)+k int(v_i-s_i)^2 dmu},
    N_p(s;mu)=int (K mu)^(1-p)[K(s^m mu)]^p.              (A2)

Every s_i is a function of the ORIGINAL source phase, independent
of hidden output and receiving mark. The actual row below maximizes
A2's own raw Euler test; neither the old power law nor CPL is reused.

## 2. Existence, uniqueness and smooth canonical source values

Monotonicity of N_p permits replacing any trial s by min(s,v),
decreasing both terms in A2. Thus the infimum can be restricted to
`0<=s<=v<=1`. Relaxed graph measures on (z,s), with marginal mu and
this closed constraint, form a tight weakly compact family. The
colored measure is `nu(dz)=int s^m dgamma_z(s)mu(dz)`.
Gaussian convolution and the output-tail Holder bound

    int_E P^(1-p)A^p<=[int_E P]^(1-p)[int_E A]^p          (A3)

give continuity of the power value under these weak limits.
The quadratic penalty is continuous as well. Replacing a relaxed
source by its conditional mean decreases its colored measure by
Jensen and decreases its quadratic penalty. Therefore a deterministic
minimizer exists. The strictly convex quadratic penalty makes it
unique mu-almost everywhere. This argument also covers a zero slot.

For a nonzero slot write

    A=K(s^m mu), R=A/P, P=K mu, B=K(R^(p-1)),
    J=K(R^p), C=s^mB, pi_s=2s^(m-1)B.                  (A4)

A nonzero native slot cannot have s=0 at its minimizer: a small trial
t v has quadratic power cost and a strictly linear improvement of
`k int(v-tv)^2`. Source stationarity consequently gives the canonical
representative at every phase

    s+(B/k)s^(m-1)=v, 0<=s<=v,
    pi_s=2k(v-s), pi_eff=c pi_s<=2(k+1)v.              (A5)

For positive B and v the implicit left side has derivative
`1+(m-1)(B/k)s^(m-2)>=1`, so this representative is unique and
smooth in its smooth positive arguments. It extends with s=0 at
v=0. Since m>=8, the required physical second derivatives extend
there too at each fixed positive band. There is no clipping corner.

As in CPL, a positive colored mass in a compact gives a Gaussian
lower bound for A. Multiplication by the outer Gaussian in B leaves
a strictly positive quadratic tail proportional to p. Hence B and
its needed physical derivatives are finite on source compacts at
fixed p. No uniform bound as p tends to zero is inferred here.

## 3. Bounded raw Euler test and its zero-slot derivative

The exact original-mu Euler test from QSE is

    Psi_i=c[(1-p)J_i+pC_i+k(v_i-s_i)^2],
    Psi=sum_i Psi_i.                                  (A6)

Since `C_i=k s_i(v_i-s_i)`,

    0<=Psi_i<=c(1+k v_i^2), 0<=Psi<=c(2+k).           (A7)

The native material derivative is pi_eff in A5. It is bounded by
`2(k+1)v_i`, including arbitrarily small native features.

For a trial prior whose slot vanishes, the canonical raw continuation
is

    Psi_i(z)=c k v_i(z)^2=(k+1)v_i(z)^2.               (A8)

It is the true one-sided mu derivative. Indeed adding epsilon mass
on a compact with v>0 creates a power cost at least
`c_0 epsilon^p ||s||_m^2`, while its maximal linear penalty improvement
is at most `2k epsilon ||s||_1`. Optimizing saves only
`O(epsilon^(2-p))=o(epsilon)` relative to s=0. The first variation
is therefore exactly A8. At an actually inactive sending source,
v=0 and its material price remains zero; A8 does not invent a new
colored population or positive source derivative there.

The matched full Euler test is the object differentiated in the
current. It is globally bounded, continuous and physically C^2
on fixed positive nonzero bands. No separately singular negative
power term is assigned a generator outside this matched expression.

## 4. Weak-prior continuity and a quantitative actual positive band

The relaxed-graph proof gives lower continuity of the value when
mu varies weakly in a tight family of fixed mass, the native fields
vary with their fixed classical regularity, and positive Gaussian
parameters vary on their declared compact band. For the upper bound,
approximate the old minimizer in L^m(mu) by bounded continuous compact
source functions clamped between zero and v. Minkowski for the
conditional L^m norms and their outer L^2 norm gives continuity of
the power value in that approximation; the quadratic penalty is
continuous. The same approximate source may then be used on the
new priors. This proves value continuity without an output cutoff.

Uniqueness forces all relaxed optimal graph limits to equal the old
optimizer. Thus colored measures converge weakly and A,P locally
uniformly. If limiting colored mass is positive, the Gaussian lower
bounds above provide a common integrable bound for B on source
compacts. The implicit equation A5 then gives local convergence of
s and of A6. If colored mass vanishes, B tends locally to infinity,
s tends to zero, J tends to zero, and `C=k s(v-s)` tends to zero.
The full raw test converges to A8. Bound A7 handles occupation tails.
These are exactly the joint-weak continuity properties required by
the bounded-test actual selector.

There is an explicit positive colored-mass bound on actual histories
for EVERY fixed k>0; no large-k choice is needed for existence. Let
M=mu(1), `U_i=int v_i^2 dmu>=b_* M>0`. We have N_p(v_i)<=M.
Testing s=t v_i and minimizing over t gives an improvement over
s=0 of at least

    Delta_i=k^2 U_i^2/[N_p(v_i)+k U_i].                 (A9)

At the actual optimum that same improvement equals
`2k int v_i s_i-k int s_i^2-N_p(s_i)` and is at most
`2k int s_i`. Consequently

    int s_i dmu>=M k b_*^2/[2(1+k)]=:M b_s>0,
    int s_i^m dmu>=M b_s^m>0.                         (A10)

The true own-cohort height estimate in A1, with its actual entrance
defect, supplies b_*>0 on the chosen two-cohort band. For example
if each cohort has mass fraction at least w_*>0 and its own mean
v_i is at least 3/4, Jensen on that cohort permits
`b_*=9w_*/16`. No evolved cohort is replaced by an atomic prior.
A10 is uniform over those actual histories at fixed p,k. Current-time
features evaluated on sufficiently fine lagged marginals have the
same positive band. Before both cohorts are present, the original
feasible reference or the bounded zero-slot continuation is used.

## 5. The new actual source-feasible raw optimizer

At a fixed finite symmetric controlled annulus and a trial marginal,
compute A6 from the NEW quadratic infimum and maximize its full raw
paired increment over the SAME box and source constraint A1. The
inactive source inequality is automatic. The native strict reference
and its full J/B margin give the same Slater condition as VSL.
The raw coefficients are predictable through the current-time lagged
construction, bounded on the annulus and jointly weakly continuous
by Section 4. SLO/RFL therefore give a common tag-blind actual law
whose row is a raw optimizer for A2 on this annulus.

Remove the time lag and optimization tolerance in the prescribed
order, then take the legal annular/source-approximation limits with
their actual errors. All native receiving marks and both source
constraints remain A1. On actual positive bands A10 supplies the
fixed-stage Gaussian domination needed for the full-current envelope
identities; alternatively keep common finite annuli and pass their
nonnegative receiving pieces as in QSE. The source decision s has
no independent physical dynamics, and its variation is canceled by
the variational envelope theorem rather than discarded.

The native own-height, pooled source/action and fixed baseline ledgers
depend only on A1, so they hold on THIS new law. In particular the
bounded pi_eff can multiply their original sending-source action.
No transported-posterior action or old optimizer is substituted.

## 6. Current, gap and actual sign statements retained on this law

QSE's exact physical identity is now on its own actual law:

    P_Q=c P_power,s+c k|Delta(v-s)|^2.

The full constant physical floor retains BRH; the extra receiving
square is nonnegative. The deterministic Gaussian copy is exactly
the old optimized-s Fisher derivative from QSE, with no extra copy
for the minimization. QSE's original native baseline, fine upper
bound and coarse fixed-factor lower gap are unchanged.

The nonnegative raw gap and price defect are exactly

    g=Psi_i-v_i^2>=0,
    |pi_eff-2v_i|^2<=4k g,
    int sum_i g_i dmu=Q_k-int sum_i v_i^2 dmu.          (A11)

For reference the active paired native completion can also be
written without introducing an auxiliary field law:

    delta_w^2 Psi_i-pi_eff delta_w^2 v_i
      =delta_w^2 g_i+(2v_i-pi_eff)delta_w^2 v_i
                           +|Delta_+v_i|^2+|Delta_-v_i|^2. (A12)

On its actual source optimizer, SPS/CSR's exact KKT sign still says
that completed controlled excess on `delta^2(1-v_i)>=0` is
nonnegative. Outside both active supports the constraints are
automatic and the raw optimizer selects only nonnegative raw marks.
Any adverse selected excess is therefore confined to the genuine
active down branch, with the signed source capacity and its slack
retained. Bounded pi_eff does NOT imply a bounded raw shadow lambda.

The large-mark relative inequality of QSE is available on a remaining
allocated physical row, but its small-mark adaptation debit remains.
Neither A11 nor A12 pays that debit by itself. This note completes
the new objective's actual-law interface, not the unrestricted
regularity proof.

