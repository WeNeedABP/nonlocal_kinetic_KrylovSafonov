# An actual-law gap below the forecast power maximum

Date: 2026-11-19. Author: `/root/regularisation_challenge`.

Status: proved auxiliary actual-law theorem; independent audit requested.
This does not establish the target spatial occupation estimate or the
target Hölder theorem. It turns the new instantaneous original-row
collision estimate into a quantitative statement along the same
conservative kinetic law. Literal killed-law sources are retained.

The forecast-average proposal and the suggestion to use a fixed scale
and `q=2` are due to `/root`. The collision input is
`duality_forecast_average_collision_coercivity.md`, frozen blob
`df6f90459f90f53b60cf6a6196f881cbc84b9445`, independently audited in
`audits/challenge_audit_forecast_average_collision.md`, blob
`91e7b30e5ef29a0f25727eeb4c9a9379b77d6d6d`.
The same-source bound uses
`root_bessel_reciprocal_source_bound.md`, blob
`16b355f6f9e7ebe0b444a5687b4eab15ff7aa25c`.

## 1. Statement for an existing conservative law

Let `(X_t,V_t)` be an existing conservative kinetic martingale law,
`dX_t=V_t dt`, whose original velocity jump compensator has the
increment-even density

`k_t(w)|w|^(-d-sigma) dw dt`,

with `0<sigma<2` and `lambda<=k_t(w)<=Lambda`. The row may depend
measurably on the original source and time. The argument also permits
a predictable row with the same pointwise properties. No new law or
coefficient is constructed here. Let `mu_t` be its finite positive
phase law of conserved mass `M>0`. There is no density, initial
velocity moment, or spatial moment assumption.

Fix a Bessel parameter `m>0`. Put `b=1-sigma/2`,
`J=Psi_m*_v`, and, for a fixed observation scale `h>0`,

    epsilon=h^(1/sigma),      delta_x=h epsilon,
    m epsilon^2<=1,
    omega(u)=(15/16)(1-u^2)^2,        -1<=u<=1.

For `|c|<=h`, define the observation of any finite positive prior by

    f_c(y,v)=int G_(delta_x^2)(y-X-cV)G_(epsilon^2)(v-V)
                                                        mu(dX,dV),
    g_c=J f_c,
    F_c(mu)=W int f_c^q g_c^(1-q),
    Fbar_h(mu)=int omega(u)F_(hu)(mu)du,
    W=M_Psi(epsilon)^(q-1),
    M_Psi(epsilon)=int_(|w|<=epsilon)Psi_m(w)dw.       (A1)

The primary theorem takes **`q=2`**. No small-power limit is needed.
The proof below also holds for each fixed `q=1+a in (1,2]`, with
its corresponding constants. Write

    F_delta(h)=F_c(delta_z),
    r0=G_(epsilon^2)(0)/(J G_(epsilon^2))(0),
    C0=W r0^a,
    Dbar_h(mu)=M F_delta-Fbar_h(mu),
    z_h(mu)=Dbar_h(mu)/(M F_delta).                   (A2)

The point value is independent of `c,z,delta_x`, and the audited
instantaneous results give

    0<=z_h<=1,
    C0 q^(-d/2)<=F_delta<=C0,
    c_(d,b)<=C0<=C_(d,b),
    Collision_bar<=h^(-1)[-nu_a C0 M+B_a Dbar_h],      (A3)

where `nu_a>0`, `B_a<infinity` depend only on the ellipticity tuple,
dimension, order, and fixed `a`. Explicit choices are `nu_a=kappa_a`
and `B_a` from (F20) of the cited collision note.

Set

    eta_a=min{1/4, nu_a/(4B_a), nu_a^2/160}.           (A4)

Then, at every time after the birth of this conservative cohort,

    z_h(mu_t)>=min{eta_a, nu_a t/(2h)}.               (A5)

Equivalently, after the explicit time `2 eta_a h/nu_a`,

    Fbar_h(mu_t)<=(1-eta_a) M F_delta(h).              (A6)

The constants are independent of the initial law, `h`, and `m`,
subject to the displayed observation-scale restriction. The theorem
concerns an averaged sharp power functional. It does not assert a
phase density or a spatial density.

## 2. Exact fixed-scale transport identity

For a prior transported by free flight for time `s`, the observation
at forecast `c` is exactly the original observation at `c+s`.
Consequently, when the transport action is initially justified by
a finite first velocity moment,

    Transport(Fbar_h)
       =int omega(u) partial_c F_c|_(c=hu) du
       =-h^(-1) int omega'(u)F_(hu)du
       = h^(-1) int omega'(u)D_(hu)du.               (A7)

The boundary term vanishes because `omega(1)=omega(-1)=0`.
The last equality uses `int omega'=0`, with the *exact* common
point maximum retained.

Every slice deficit satisfies `0<=D_c<=M F_delta`. Also

    int_(-1)^1 omega'(u)^2/omega(u)du=10.             (A8)

Weighted Cauchy--Schwarz therefore gives

    |Transport(Fbar_h)|
       <=h^(-1)sqrt(10 M F_delta Dbar_h).            (A9)

In particular the transport cost is small near the point maximum;
no original velocity moment appears on the right side. The moment
used to justify the identity will be removed below by stopping the
same original law and retaining its literal exit measure.

## 3. The differential barrier at fixed h

For a conservative law for which the nonlinear chain rule is
justified, `M`, `F_delta`, and `h` are constant in physical time.
Combining (A3) and (A9) gives

    d/dt z_h(mu_t)
       >=h^(-1)[nu_a C0/F_delta-B_a z_h-sqrt(10 z_h)]
       >=h^(-1)[nu_a-B_a z_h-sqrt(10 z_h)].          (A10)

If `z_h<=eta_a`, then (A4) gives

                     d/dt z_h>=nu_a/(2h).           (A11)

Thus a nonnegative deficit rises at this definite speed while it is
below `eta_a`, and it cannot cross that threshold downward. The
scalar comparison with `min{eta_a,z_h(mu_0)+nu_a t/(2h)}` proves
(A5). It is enough to use `z_h(mu_0)>=0`; no claim about the
fine-scale initial face or a limiting initial entropy is required.

This is why the fixed-scale argument works for `q=2`. The positive
auxiliary reaction does not occur in this physical-time comparison.
The small-mark radius already present in the collision theorem pays
its baseline `a` cost at any fixed exponent in `(1,2]`.

## 4. A chain rule for bounded-velocity killed laws

This section gives a direct justification sufficient for the
actual-law theorem; it does not assume a density of `mu_t`.

Suppose first that the initial velocities lie in `B_(R/2)`, and
let `tau_R` be the first actual exit of `V_t` from `B_R`. Use the
subprobability law

    mu_t^R=E[delta_(X_t,V_t) 1_(t<tau_R)]

with the original mass factor `M` if needed. The stopped martingale
identity, with every postjump receiving value unchanged, is

    T mu^R=L_k^* mu^R-e_R,
    e_R(dt,dz)=E[1_(tau_R<infinity)
                              delta_(tau_R,Z_tau_R)(dt,dz)].    (A12)

Here `e_R` is the literal positive exit law at the actual receiving
phase, not the prejump phase and not a bounded replacement. Its
total mass up to time `t` is `M-mu_t^R(1)`.

On a compact physical time interval and at the fixed positive `h`,
the observed transport current is integrable in `L1` because the
preexit original velocities satisfy `|V|<=R`:

    ||grad_y S_c(V mu^R)||_1
                   <=C (h epsilon)^(-1) R mu^R(1).   (A13)

The full original collision, after the observation map, is also
integrable in `L1`. Pairing the original even marks before taking
the norm gives

    ||S_c L_k^* mu^R||_1
       <=C Lambda mu^R(1)
          int min{|w|^2/epsilon^2,1}|w|^(-d-sigma)dw
       <=C Lambda epsilon^(-sigma)mu^R(1),           (A14)

uniformly in `|c|<=h`. Indeed the source jump shifts the observation
mean by `(cw,w)`, whose squared precision is at most
`2|w|^2/epsilon^2`. The bound concerns the entire paired generator;
an absolute first-difference estimate would be invalid at small
marks when `sigma>=1`.

The observed exit term has `L1` variation at most the mass of `e_R`,
and `J` is an `L1` contraction. Thus `f_c,g_c` are locally `L1`
absolutely continuous in time apart from the finite-variation
source. They remain positive and satisfy the exact universal ratio
`f_c/g_c<=r0`. The derivatives of the scalar perspective are
`q r^a` and `-a r^q`, both bounded at the fixed observation scale.
The elementary `L1` chain rule therefore applies to `F_c` and its
forecast average. This proves the physical collision and transport
identities for these killed laws. No spatial moment is needed.

For a source atom in time one can use the exact line integral of
the first variation along the positive segment between the two
phase measures. The common-source bound below is uniform on that
segment. Thus a finite-variation formulation gives the same
comparison without assuming that the exit-time law has a density.

## 5. The combined source test and a source comparison principle

Write `U_(h,c)=D_mu F_c` and `Ubar_h=int omega U_(h,hu)`.
The exact original source test is

    U_(h,c)=W S_c^*[q r^a-a J(r^q)].                 (A15)

For each fixed observed position, `f_c` is a velocity Gaussian
convolution of a positive conditional measure. The audited
reciprocal-potential lemma therefore applies on that fiber:

    r<=r0,       ||Jr||_infinity<=C ell_h,
    ||Ubar_h||_infinity<=C ell_h,                    (A16)

where, for fixed `m`, one may take `ell_h=C_m(1+|log h|)` on a
bounded admissible scale interval. Equivalently, a dimensionless
choice is a structural constant times
`1+|log(sqrt(m) epsilon)|`. The useful step is
`W J(r^q)<=W r0^a Jr=C0 Jr`; the numerator and denominator
receive the *same original source*. The sign between the two
terms of (A15) is retained.

More generally, let a positive phase evolution have a signed
finite-variation original source `S`, mass `M_t>=M_*>0`, and a
legitimate observed chain rule as above. At fixed `h`, the source
first variation of the normalized gap is

    D_mu z_h[S]
      =M_t^(-1) int [(1-z_h)-Ubar_h/F_delta] dS.       (A17)

Because `0<=z_h<=1` and `F_delta` has a uniform positive lower
bound, its absolute value is at most

                  C ell_h |S|/M_*.                  (A18)

For atoms, the same bound follows by integration along the positive
segment, whose mass remains at least `M_*`. Define the exact paid
source variation

    E_h(t)=C ell_h |S|((0,t] x phase)/M_*.            (A19)

Adding this nondecreasing function to the normalized gap removes
all adverse source variation. Whenever `z_h+E_h<eta_a`, one also
has `z_h<eta_a`, so its continuous derivative is at least
`nu_a/(2h)`. Source jumps cannot decrease the sum. The ordinary
one-dimensional barrier argument gives

    z_h(mu_t)>=min{eta_a,z_h(mu_0)+nu_a t/(2h)}-E_h(t).
                                                               (A20)

This formula retains actual births, exits, and signed remainders.
It does not classify an arbitrary large source as negligible.

## 6. Removing the stopping without a first moment

The original increment-even upper stable bound gives the elementary
maximal estimate

    e_R((0,t] x phase)
        =M P(tau_R<=t)<=C Lambda M t R^(-sigma),       (A21)

provided the cohort starts in `B_(R/2)`. A direct proof is to split
the original marks at `R/4`. The probability of any larger mark
is at most `C Lambda t R^(-sigma)`. The compensated smaller-mark
martingale has expected quadratic variation at most
`C Lambda t R^(2-sigma)`. The maximal `L2` inequality then bounds
an excursion of size `R/2` by the same `t R^(-sigma)` quantity.
Evenness removes the annular truncation drift. This proof never
uses a first moment of the unbounded original large jumps.

For sufficiently large `R`, `mu_t^R(1)>=M/2` through any chosen
finite horizon. Apply (A20) with `S=-e_R` and use (A21):

    z_h(mu_t^R)>=min{eta_a,nu_a t/(2h)}
                           -C ell_h Lambda t R^(-sigma).       (A22)

At each fixed `h,t`, the killed law converges to the original law
in total variation as `R` tends to infinity. The pointwise ratio
bound makes `Fbar_h` continuous along this convergence; this also
follows by integrating its uniformly bounded fixed-scale first
variation along the positive segment. The masses tend to `M`.
Thus (A22) yields (A5) for every initial law with bounded initial
velocity support, with no moment assumption at positive times.

For an arbitrary initial law, restrict the same original histories
to the immutable initial event `|V_0|<=R0`. This subcohort retains
the original predictable compensator and has bounded initial
velocity support. Apply the result to it. Positive homogeneity
and convexity give

    Dbar_h(mu_good+mu_bad)
                    >=Dbar_h(mu_good)+Dbar_h(mu_bad)
                    >=Dbar_h(mu_good).               (A23)

Divide by `M F_delta`, then let `R0` tend to infinity. The good
mass tends to `M`; the constants in (A5) do not depend on `R0`.
This proves the theorem for every finite initial phase law.

The stopping argument is a proof device on the given original law.
It does not approximate its coefficients, condition on an event in
the future, or substitute an unrelated conservative law. Its only
discarded mass is recovered in the limit after its literal exit
source has been explicitly paid.

## 7. Optional moving-age extension and the exact moving maximum

The following is useful for a future entropy ledger, but is not
needed for the primary `q=2` theorem.

Let `p=2/sigma`, `epsilon=h^(p/2)`, and retain a general
`q=1+a in (1,2]`. The point maximum is

    F_delta(h)=W(h)P_q(epsilon),
    P_q(epsilon)=int phi_epsilon
                   [phi_epsilon/(J phi_epsilon)]^a.   (A24)

Both point densities run the same velocity heat flow. Hence

    d_(epsilon^2) P_q
       =-(qa/2) int phi_epsilon r_epsilon^a
                                      |grad log r_epsilon|^2.  (A25)

The positive Gaussian variance mixture gives
`|grad log r_epsilon(v)|<=|v|/epsilon^2`. Moreover
`r_epsilon^a` is radial nonincreasing, so weighting a centered
Gaussian by it can only decrease its second radial moment:

    int |v|^2 phi_epsilon r_epsilon^a
                  <=d epsilon^2 P_q.                (A26)

For example, (A26) follows by the nonpositive covariance of an
increasing and a decreasing function of the Gaussian radius.
Thus

    -pqa d/(2h)<=P_q'(h)/P_q<=0,
    -pqa d/(2h)<=F_delta'/F_delta<=pa d/(2h).          (A27)

For the second line use `0<=W'/W<=pa d/(2h)`. More significantly,
the exact difference is

    F_delta'/F_delta-W'/W=P_q'/P_q.                  (A28)

Now let `h=kappa t`, with fixed `kappa>0`, and differentiate the
forecast average in `h`. At fixed forecast `c`, common Gaussian
heat gives a nonnegative perspective dissipation `I_h` and the
reaction `(W'/W)F_c`. The change `c=hu` adds

    h^(-1) int psi(u)D_(hu)du,
    psi=omega+u omega',
    int psi=0,       int psi^2/omega=5.              (A29)

Consequently the normalized actual-law gap, wherever the chain
rule is justified, obeys

    d/dt z_(kappa t)(mu_t)
       >=h^(-1){nu_a-B_a z
          -[sqrt(10)+kappa sqrt(5)]sqrt(z)
          -kappa pqa d/2},                           (A30)

apart from the same bounded source variation. The discarded common
Gaussian dissipation has a favorable sign. The sharp-weight
reaction cancels exactly by (A28), leaving only the point heat cost.

Choose `a` sufficiently small, after fixing `kappa` and the
ellipticity tuple, so `kappa pqa d/2<=nu_a/4`. This is possible
because `nu_a>=c lambda a^(sigma/2)` and `sigma/2<1`. Define

    eta'_a=min{1/4,nu_a/(4B_a),
             [nu_a/(4(sqrt(10)+kappa sqrt(5)))]^2}.    (A31)

Below that gap, (A30) gives `z'>=nu_a/(4h)`. Since
`int_(0)^t ds/(kappa s)=infinity` and `z>=0`, the scalar barrier
then forces `z>=eta'_a` for every positive age. No limiting
initial face is assumed. With a source, the same conclusion is
weakened by `C/M_* int_(0)^t ell_(kappa s) d|S|(s)`.

For the literal killed exit source in (A12), (A21) and Stieltjes
integration by parts give

    int_(0)^t [1+|log(kappa s)|] de_R(s)
       <=C Lambda M R^(-sigma)t[2+|log(kappa t)|]      (A32)

on an admissible bounded scale interval, with a harmless fixed
parameter constant. This tends to zero as `R` tends to infinity.
Thus the same-original-law stopping argument also justifies the
moving-age variant. It requires the small exponent chosen in
(A31), unlike the fixed-scale theorem.

## 8. Precise remaining obligation

The theorem gives a uniform nonmaximality estimate for a bounded,
scale-normalized observation functional along every actual law.
It is compatible with singular original phase laws. A uniform gap
at every admissible scale is not yet a summable information budget
or a spatial occupation estimate. The next substantive task is to
convert this repeated same-law loss into a quantitative spatial
projection estimate, or to show by a concrete model that an
additional functional is required. No such conversion is claimed
in this note.
