# Gaussian forward laws: normalization, auxiliary cycles, and physical superposition

Date: 2026-11-17 UTC. Author: `/root/audit_pressure`.
Identifier: **GFS27**, version 1.
Status: complete proposed auxiliary theorem; independent audit requested.
The unrestricted Holder target remains unresolved.

The Gaussian natural row has exponential growth, so the direct global
growth check in NRS27 does not apply to it. This note constructs a
representation of a GIVEN Gaussian forward marginal curve. It uses a
normalized generator on an auxiliary spacetime state, an artificial
restart only in that auxiliary proof, and an exact removal of its killing.
The final physical law has the given initial measure and marginal curve,
the complete prescribed natural row, and no artificial restart.

This is different from taking a weak limit of actual prelimit paths with
an additional predictable row control. Here the physical multiplier is
a specified BOREL STATE ROW throughout, and occupation convergence in
TOTAL VARIATION pays its passage to the final martingale problem. No
Markov selection or uniqueness is assumed.

## 1. Precise finite-interval input

Fix T>0, D>=1, 0<sigma<2, and 0<lambda<=Lambda. Write

    nu(dw)=|w|^(-D-sigma)dw,
    g(v)=exp(-a|v|^2),  W(v)=1/g(v),
    F(v)=exp(2a|v|^2)<v>^(-D-sigma),                 (GFS1)

where a>0 is fixed. A constant amplitude in g changes neither Q nor H
and may be retained in an underlying native source construction. Let
q(t,x,v,w) be Borel and satisfy

    q(t,x,v,w)=q(t,x,v,-w),   lambda<=q<=Lambda.

The physical operator is the COMPLETE natural kinetic operator

    A_t phi=v.grad_x phi+PV int [phi(x,v+w)-phi(x,v)]Q_t(x,v,dw),
    Q_t(x,v,dw)=q(t,x,v,w)g(v+w)/g(v) nu(dw).         (GFS2)

The PV uses paired original increments. Q itself is not assumed even.
All receiving velocities are present. Fix the canonical truncation
ell=1/2 in Euclidean phase space. Its velocity drift is

    b_ell(t,x,v)=int_(|w|<=ell)
          w q(t,x,v,w)[g(v+w)-g(v)]/g(v) nu(dw).     (GFS3)

Suppose mu_t, 0<=t<=T, is a narrowly continuous probability curve that
satisfies the conservative forward equation for A_t, with full test
integrability, and suppose

    mu_0(W)<infinity,
    int_0^T mu_t(W)dt<infinity,
    int log(2+|x|)mu_0(dx,dv)<infinity.              (GFS4)

Only the last displayed assumption is needed to control the jump from
an auxiliary current state back to the original initial measure. A
native initial spatial p-moment for any p>0 suffices; no high spatial
moment or compact spatial birth is assumed. The velocity logarithmic
moment follows from mu_0(W)<infinity.

Then there is a conservative cadlag physical law with these marginals,
initial distribution EXACTLY mu_0, no continuous velocity martingale,
jump compensator Q_t(X_t,V_(t-),dw)dt, canonical drift GFS3, and

    X_t=X_0+int_0^t V_s ds.                         (GFS5)

For two constant-mass original colors, apply the assertion separately
to each normalized color curve for the SAME q and mix with the original
masses. The color remains immutable. If an additional original record
is present as an immutable coordinate in the GIVEN forward equation,
it can likewise be retained, subject to its initial logarithmic moment.
No birth record that was mixed out of the input is reconstructed.

If a specified true channel a_* eta(dv'), eta=g^2/int g^2, is contained
in Q, it can be marked without changing GFS2; Section 8 gives the exact
construction and receiver identity. An elementary Gaussian bound
`sup_(v,v') g(v)g(v')|v'-v|^(D+sigma)<infinity` guarantees such a
structural channel. When applying the theorem to GSN27, retain its
already specified channel and original source normalization.

## 2. Published input and elementary full-row estimates

The only superposition input is Roeckner--Xie--Zhang, *Superposition
principle for non-local Fokker--Planck--Kolmogorov operators*, Theorem
1.5, with Definitions 1.1 and 1.3 and conditions (1.18)--(1.19):

<https://bibos.math.uni-bielefeld.de/preprints/19-10-562.pdf>.

The primary statement was checked directly for this note. It realizes
a continuous probability solution on the infinite auxiliary time
half-line when the small-jump second moment has at most quadratic
growth, the canonical drift has at most linear growth, and the
nonsymmetric large-jump logarithmic expression is globally bounded.
It does not require uniqueness or a nondegenerate jump direction.

Gaussian g and its first derivatives are globally bounded. Pairing
the small original marks gives

    |b_ell|+int_(|w|<=ell)|w|^2 Q(dw)
                +int_(|w|>ell)Q(dw) <=C W(v),
    int_(|w|>ell)log(1+|w|)Q(dw)<=C W(v).           (GFS6)

For example the small drift uses
`|g(v+w)-g(v)|<=||grad g||_infinity |w|`; the full large logarithmic
tail uses g(v+w)<=1 and the integrability of
`log(1+|w|)|w|^(-D-sigma)` outside B_ell. No receiving cutoff is made.
Consequently, for any compact smooth physical test phi,

    |A_t phi(x,v)|<=C_phi W(v).                    (GFS7)

The exact Gaussian pair bound and inward large-mark lower bound give

    H=(L_q g)/g>=-C,
    L_qg>=c<v>^(-D-sigma)-C g,
    L_Q W=-H W<=C-cF.                             (GFS8)

The second inequality follows by retaining receiving velocities in a
fixed ball at large senders, bounding the remaining large negative
part by Cg, and pairing the small marks. The last inequality first
gives `CW-cF`, then absorbs W into a smaller multiple of F outside
a fixed compact set. These are the full-tail identities used in
GSN27; they do not insert exp(b|v|^2), b>a, into the generator.

We use GLG27's localized reciprocal argument only AFTER an actual
conservative natural law has been obtained on a finite physical
interval. For any such law with arbitrary initial mu_0 satisfying
GFS4, it implies

    E[W(V_tau)]<=exp(CT)mu_0(W), tau<=T,
    E[W(V_(tau+s))|F_tau]<=exp(Cs)W(V_tau)          (GFS9)

whenever the times lie in the interval; bounded subsequent stopping
times are allowed as well. To see the arbitrary-initial version,
leave the initial measure unchanged in GLG3. Under its equivalent
original law the inverse density gives
`W(V_tau)/Z_tau=W(V_0)exp(-int_0^tau H)`.
The first bound follows from H>=-C, and the conditional argument
restarts the same identity at tau. Initial information is unchanged.
This does not condition a fresh product receiver on its realized V.

Localizing GFS8 at the ACTUAL velocity exit, retaining the overshoot,
and then using Fatou proves for the same actual law

    E int_0^T F(V_s)ds <=C_T[1+mu_0(W)].            (GFS10)

The localized unbounded W receiving term is legitimate because
`W(v+w)Q(dw)=q(t,x,v,w)nu(dw)/g(v)` on the entire large tail.
The positive stopped endpoint term can be discarded. This is the
restoring occupation bound; it is distinct from any deterministic
endpoint exponent upgrade.

## 3. A finite invariant measure for a normalized auxiliary operator

Write s for a PHYSICAL TIME COORDINATE and u for auxiliary running
time. On 0<=s<T put

    f(s)=1-s/T,   r(s)=1/(T-s),
    h(s,v)=1+W(v)+r(s).                            (GFS11)

The auxiliary state is (s,x,v). Define the autonomous operator

    G Phi(s,x,v)=h(s,v)^(-1){
       partial_s Phi+A_s Phi
       +r(s)[int Phi(0,x',v')mu_0(dx',dv')-Phi(s,x,v)]}.
                                                          (GFS12)

The last term is an AUXILIARY restart. It is not a physical source,
not a physical eta reset, and not retained in the final law. Its new
phase point is drawn from the exact original mu_0, with no selection
by the outgoing state or by a future decoder.

Set

    Z=int_0^T f(s) int h(s,v)mu_s(dx,dv)ds,
    bar_mu(ds,dx,dv)=Z^(-1)h(s,v)f(s)mu_s(dx,dv)ds. (GFS13)

GFS4 gives 0<Z<infinity, because `int_0^T f(s)r(s)ds=1`.
The physical weak equation, with integration by parts in s, gives

    int_0^T f(s)mu_s[(partial_s+A_s)Phi]ds
       =-mu_0[Phi(0)]+int_0^T f(s)r(s)mu_s[Phi(s)]ds.

The auxiliary restart in GFS12 cancels the right side exactly.
Thus `bar_mu(G Phi)=0`: the constant auxiliary marginal curve bar_mu
is a weak solution. Tensor time tests and the integrability GFS7
justify the integration by parts; f(T)=0 removes the upper time face.

Here is the full Euclidean growth verification needed for RXZ.
The physical small drift, small second moment and large logarithmic
tail, divided by h, are bounded by GFS6 and h>=W. The x drift v/h
is bounded. The physical-time-coordinate drift is 1/h<=1. The
auxiliary restart rate r/h is <=1. Its small-jump canonical drift
correction is

    (r/h) int 1_(|Delta|<=ell) Delta mu_0(dz'),
    Delta=(-s,z'-z),                               (GFS14)

and has norm at most ell; its small second moment is at most ell^2.
The large restart jump satisfies

    log(1+|Delta|/(1+|(s,z)|))
                          <=C_T+log(2+|z'|).

Its integral is finite by GFS4. GFS14 must be INCLUDED when the
uncompensated restart is written with the common ell truncation.
All estimates use the nonsymmetric logarithmic condition (1.19).

Extend G to the rest of Euclidean spacetime by the zero operator
outside 0<=s<T. This is a Borel global operator satisfying the same
growth condition. The stationary measure gives no mass to that
extension. RXZ therefore supplies an actual conservative auxiliary
cadlag law on u>=0 with one-time marginals bar_mu for EVERY u.
Joint stationarity, ergodicity and a Markov property are not asserted.

## 4. Every auxiliary cycle ends; the physical clock is strict

Identify the auxiliary restart times sigma_1<sigma_2<... from the
restart jump kernel. Their rate is at most one, so they cannot
accumulate in finite auxiliary time. Between them the physical time
coordinate obeys

    ds/du=1/h(s,V_u)>0,    ds/du<=T-s.              (GFS15)

The coordinate has no other jump or continuous martingale component.
It remains nonnegative; every restart sends it to zero. A path
starting below T cannot reach T in finite auxiliary time by GFS15.
The clock is strictly increasing on every nonempty interval without
a restart, since its positive integrand is finite everywhere along
the actual cadlag state path. In particular it never freezes.

There are infinitely many auxiliary restarts almost surely. This
point cannot be replaced by an unproved nonexplosion assertion for
the unnormalized row. Here is a proof using only the prescribed
one-time auxiliary marginals. Let K_n exhaust

    {0<=s<T, |(x,v)|<infinity}

by compact sets with s<=T-1/n. On K_n the function h is bounded.
During ANY single cycle, the total auxiliary occupation of K_n is
at most `T sup_(K_n) h`, because physical s increases and its total
increase is at most T. On the event that there are only finitely
many restarts, the final infinite cycle therefore has finite
occupation of every K_n. Hence

    lim_(L->infinity) L^(-1)int_0^L 1_(K_n)(state_u)du=0

on that event. The averages are bounded by one. Their expectations
are exactly bar_mu(K_n) for every L, so reverse Fatou gives

    bar_mu(K_n)<=P(infinitely many auxiliary restarts).

Let n increase. Since bar_mu(K_n)->1, the probability on the right
is one. Thus every post-restart cycle ends after finite auxiliary
time, and no positive-probability collection of cycles is lost by
an infinite normalized-clock stall.

The expected number of restarts before auxiliary time L is

    E N_L=int_0^L E[r(s_u)/h(s_u,V_u)]du=L/Z.        (GFS16)

This uses the stationary ONE-TIME marginals only.

## 5. Actual cycles, exact survival, and occupation in total variation

For each restart sigma<=L take its COMPLETE subsequent cycle up to
the next auxiliary restart. Average these cycle laws with the
counting measure and divide by E N_L=L/Z. Denote the resulting
probability law by P_L^cyc. Optional sampling at each enumerated
restart, followed by summation, proves its localized martingale
identities. No independence of successive cycles is needed.

Its initial phase distribution is exactly mu_0, by the restart
kernel. Invert the strict physical clock GFS15 within the cycle.
The result is a physical natural law with row GFS2, killed at a time
E<T with deterministic hazard r(s). Its canonical drift is GFS3:
the time change multiplies ALL physical characteristics by h,
including compensation, and the auxiliary restart becomes only
the killing event. The pre-killing path has a left limit because
the cycle ends at a finite auxiliary time. Its killed value is a
cemetery point, not the new phase point of the next auxiliary cycle.

Every s<E is reached at a finite auxiliary time. The compensator
identity for the single killing jump implies

    P_L^cyc(E>s)=f(s), 0<=s<T.                      (GFS17)

Indeed the survival function solves
`S(s)=1-int_0^s r(t)S(t)dt`, whose unique absolutely continuous
solution is f. The cycle has no other killing or explosion.

For a bounded Borel a(s,z), compare the sum of COMPLETE physical
cycle rewards `int_0^E a(s,Z_s)ds` over restarts sigma<=L with

    int_0^L h(s_u,V_u)^(-1)a(s_u,Z_u)du.

They differ by at most two partial-cycle rewards, each bounded by
T||a||_infinity. Taking expectations and using bar_mu gives

    |E_(P_L^cyc) int_0^E a(s,Z_s)ds
                 -int_0^T f(s)mu_s[a(s)]ds|
                       <=2ZT||a||_infinity/L.     (GFS18)

This is convergence in TOTAL VARIATION of the killed spacetime
occupation measures. It is not a consequence of weak path convergence.

For every T'<T remove the auxiliary killing by the exact density

    M_s=1_(E>s)/f(s), 0<=s<=T'.                    (GFS19)

It is a bounded martingale, since the killing intensity is the
deterministic r. Its jumps occur only at killing, so it changes
that intensity to zero and leaves every physical mark and drift
unchanged. Thus it defines a conservative natural law P_L on
[0,T'] with initial mu_0. These laws are consistent as T' increases.
For bounded Borel a supported in [0,T'], GFS18 yields

    |E_(P_L) int_0^(T') a(s,Z_s)ds
                 -int_0^(T') mu_s[a(s)]ds|
                 <=2ZT||a||_infinity/[L f(T')].    (GFS20)

The occurrence of 1/f(T') is explicit. No singular change of
measure is taken at physical time T.

## 6. Nonexplosion, tightness, and the Borel-generator limit

For each fixed L the consistent laws just constructed define a law
on [0,T). Apply GFS9 on each smaller interval. Their uniform bound
gives

    P_L(sup_(s<T)|V_s|>R)<=C_T mu_0(W)exp(-aR^2).
                                                          (GFS21)

Hence velocities remain bounded almost surely on this finite
physical interval. On each velocity compact, GFS6 bounds the small
bracket, drift and large-jump rate. The small compensated martingale
has a finite bracket up to T, the drift has finite variation, and
there are finitely many large marks. Thus V has a finite left limit
at T. X has the corresponding integral limit. Extending by these
values gives an actual conservative law P_L on [0,T], with the same
characteristics. No physical time has been removed or frozen.

GFS9--10 now hold uniformly in L on [0,T]. In particular, conditional
on any stopping time tau and for small delta,

    E_(P_L) int_tau^((tau+delta) wedge T) W(V_s)ds
                                               <=C_T delta mu_0(W).
                                                          (GFS22)

Combine this with GFS6. The small compensated martingale has
expected bracket O(delta), the drift has expected variation
O(delta), and the probability of any mark larger than ell in that
interval is O(delta). The x increment has expected magnitude
O(delta), since |v|<=C W(v). Together with GFS21 and the tight
initial X distribution, these estimates give compact containment
and the Aldous increment criterion for the phase paths. Thus the
laws P_L are tight in the cadlag path topology. The same estimates
exclude a fixed deterministic jump time in any limit. They use
only the truncated bracket and large rate, not an assumed global
second velocity moment of the receiving jump kernel.

The occupation measures in GFS20 converge in total variation on
the FULL [0,T] as L increases: split off [T',T], whose occupation
mass under either probability law is at most T-T', apply GFS20,
then let T' increase to T. One can choose T-T' proportional to
L^(-1/2) to obtain an explicit O(L^(-1/2)) bound.

Take a weakly convergent path subsequence. We now pass the
martingale problem with the SAME Borel state row, not a new
conditional average of a path-dependent coefficient. For a compact
smooth phi, GFS7 and the restoring bound GFS10 imply uniformly in L

    E_(P_L) int_0^T |A_s phi(Z_s)|1_(|V_s|>R)ds
       <=C_phi sup_(|v|>R)[W(v)/F(v)]
                        E_(P_L) int_0^T F(V_s)ds ->0.      (GFS23)

The prescribed occupation measure has the same F bound by GFS20
and monotone convergence applied to bounded truncations of F.
On |v|<=R the Borel function A_s phi is bounded. Approximate it in
L1(mu_s(dz)ds) by bounded continuous functions. Total variation
occupation convergence transfers each fixed approximation error
to the P_L laws, uniformly as L increases. Multiplication by an
arbitrary bounded continuous past cylinder does not enlarge this
error except by that cylinder's supremum. Continuous approximants
pass through weak path convergence in the time integral; GFS23
then removes the velocity truncation. Endpoint evaluations pass
at every deterministic time because the increment estimates
exclude fixed jumps in the limit. This proves the full physical
martingale identities for the prescribed A_t.

For bounded continuous phase tests, path convergence and occupation
convergence identify the limiting marginal with mu_t for almost
every t. The limiting path law has no fixed jumps, and mu_t is
narrowly continuous, so the identity holds for EVERY t, including
the initial and terminal times. Local coordinate and quadratic
tests identify the characteristics GFS2--3 and the kinetic identity
GFS5. In particular no continuous velocity martingale or residual
auxiliary restart appears.

This proves the finite-interval assertion. If forward data and the
corresponding local-in-time bounds are supplied for all physical
times, apply the construction on increasing intervals. The same
compactness and Borel approximation on each fixed interval permit
a diagonal limit, giving a law with infinite physical lifetime.
The global assertion is conditional on data for the whole half-line;
finite-window data do not determine a prescribed extension beyond T.

## 7. Why the normalization does not alter the original cohort

The auxiliary stationary measure is only a device for producing
cycles. The final initial law is the literal mu_0 because every
cycle begins with that restart kernel and GFS19 starts at one.
Colorwise normalization followed by mixing uses the original color
masses. The final one-time marginals are the GIVEN curves; neither
their source weights nor any native decoder are modified.

If the input was obtained after mixing original birth timestamps,
the theorem retains precisely that input and does not create a
conditional birth-time law. If the timestamp or another original
record is actually retained in the forward equation as an immutable
coordinate, include it in the auxiliary restart target and keep its
physical generator zero. The same proof retains it. Any logarithmic
moment used for that coordinate must be checked from the actual
input, not assumed from a convenient substitute source.

In the native Gaussian use, the original weak spatial p-tail at
the first source supplies the modest initial logarithmic assumption.
GSN27 supplies the critical endpoint and restoring occupation
bounds before taking limits. Bounded-test lower semicontinuity
preserves the needed critical and restoring bounds for a forward
weak limit. This note then realizes that actual limit row if its
common Borel forward equation has already been established.

## 8. Marking the specified physical eta channel

Carry a flag U in {-1,1}, initially fair and independent. Subtract
the specified nonnegative channel a_* eta from the physical jump
kernel, and implement it as the finite jump

    (x,v,u)->(x,v',-u),   intensity a_* eta(dv').

With ell=1/2 its flag jump is outside the truncation ball. Therefore
the residual canonical velocity drift is EXACTLY

    b_res=b_ell-a_* int_(|v'-v|<=ell)(v'-v)eta(dv'). (GFS24)

For tests independent of U this subtraction recovers A_t. The
given curve mu_t tensor fair_flag solves the flagged forward
equation. Its natural small/tail bounds are GFS6 plus a structural
constant, so the entire construction above applies to it.

For Euclidean extension off the actual flag set, use destination
kappa(u)=-1 for u>=0 and kappa(u)=1 for u<0. This keeps a reset
outside the ell ball and its large logarithmic cost is bounded by
`C+int eta(v')log(2+|v'|)dv'`. The auxiliary restart draws the
initial fair flag too and has the same logarithmic estimate as
before. It is distinguished by a physical-time-coordinate jump
to zero; true physical resets leave that coordinate unchanged.
The auxiliary restart cannot occur while s=0 with positive
probability, since the time spent there is zero and its rate is
bounded. All auxiliary restarts disappear under GFS19.

The final flag flips consequently have compensator

    a_* dt eta(dv'),                              (GFS25)

in TRUE physical time. The same optional sampling and monotone-class
argument as NRS27 gives, for nonnegative Borel Psi,

    E sum_(true resets R<=T) Psi(R,X_R,I,V_R)
       =a_* sum_i int_0^T dt int rho_i(t,dx)
                                int eta(dv')Psi(t,x,i,v'). (GFS26)

At a fresh reset, the eta receiver remains mixed when conditioning
on its time and incoming location/color/history. This is exactly
the interface required for GLG27's product-start reciprocal and
for Gaussian moment estimates on actual Palm descendants. It does
not assert a common Markov transition law for different histories.

If the input has a Borel spatial color graph for dt mu_t-almost
every (t,x,v,i), the actual path law has that graph for almost every
physical time. GFS26 transfers it also to every true reset, almost
surely. This is a fixed-graph compensator identity, not a Borel
decoder transferred through weak convergence of phase paths.

## 9. Source versions and exact remaining scope

The following complete source texts were read and their hashes checked:

* GLG27, `root_localized_reciprocal_ground_change_and_gaussian_path_tails.md`,
  `6b1c9bd46e05b4bc651b473158e90b86c73b57b8`; our scoped audit is
  `../audits/audit_pressure_localized_reciprocal_gaussian_ground.md`,
  `d851ab5170645ba0dfee6a0933eb4189abc50ef9`.
* GSN27, `joint_current_gaussian_source_ground_and_native_moment_chain.md`,
  `52f55be84a1069fdd195627714488a30d665ca57`; its native source audit
  by root is recorded separately. GFS uses its full-tail Foster
  inequality, reconstructed in Section 2, not an unbounded endpoint
  generator with exponent greater than a.
* NRS27, `root_natural_forward_superposition_and_marked_resets.md`,
  `583ed9a90d7b500a2c45f8335e213ff59512fdad`; our source audit is
  `../audits/audit_pressure_natural_superposition_and_marked_resets.md`,
  `35e369ff7e94de1c1519fc24af17962988b0190a`.

GFS closes a Gaussian representation interface conditional on the
specified common forward curve and its modest moment assumptions.
It does not prove communication of two spatially separated colors,
a positive physical-time occupation density, a normal trace, a
fixed-width-to-zero-width estimate without the Student boundary
power, or the unrestricted classical Holder target. It does not
replace the separate passage from native prelimit objects to a
common forward equation. The next audit should check the auxiliary
cycle boundary accounting, exact de-killing likelihood, and Borel
martingale passage against total variation occupation convergence.

Fixed project window: 2026-11-17 08:04:46--18:04:46 UTC.
