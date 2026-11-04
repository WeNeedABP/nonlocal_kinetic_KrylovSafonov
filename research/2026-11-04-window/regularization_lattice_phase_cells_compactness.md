# Adapted lattice phase cells and strong spatial compactness

Date: 2026-11-04. Author: `/root/kinetic_regularization`.
Abbreviation: LPC. Status: complete auxiliary candidate; audit requested.

Inputs: BMK `d9479933fac674a83de5cc395096947959744770`; FCP
`feac4a3d752890436a3c837a011a8dc894611e09` and its audit
`1ca05363f0b4c65bdd8fd9d91ae95db4ad1462e2`; the measure-source averaging
reduction in TSCM `0d081b2bb06b2aa63c3e4bc5db7c564ac232c010`, audited in
`e390aec87ba71315049adc0efed8ba4482ffc7cb`.

The new construction uses an adapted monotone flag population for a
coordinate lattice clock. Its phase density is measured with respect
to the lattice counting measure. Filling velocity cells then preserves
the exact spatial marginal, and produces a horizontal flux small in
the same L^q space. This permits strong spatial compactness.

## LPC1. Clock, adapted population, and statements

Let 0<epsilon<=1, with actual compensator

    n_t(dw)=sum_(j=1)^d [a_(j,t)/(2epsilon^2)]
                   (delta_(epsilon e_j)+delta_(-epsilon e_j)),
    0<lambda<=a_(j,t)<=Lambda.                         (LPC1)

V has no other drift or noise and X'=V exactly. The predictable rates
may depend on the whole past and an initial tag. Initial phase is
deterministic; a Galilean translation can remove it. The velocity
always belongs to `L_epsilon=V_0+epsilon Z^d`.

Let S_1 be the first actual jump. For each coordinate j let T_j be the
first coordinate-j jump STRICTLY AFTER S_1, and set

    tau_* =max_j T_j.                                 (LPC2)

This is an adapted stopping time. It is the time at which all coordinate
flags, reset just after S_1, have turned on. There are structural q>1
and C<infinity such that

    E[1_{t>=tau_*}delta_(t,X_t,V_t)]dt
       =r_epsilon(t,x,v)dt dx nu_epsilon(dv),
    nu_epsilon=epsilon^d sum_(v in L_epsilon)delta_v,
    ||r_epsilon||_(L^q(dt dx nu_epsilon))<=C,           (LPC3)

and

    E min(tau_*,1)<=C epsilon^2.                      (LPC4)

For any sequence epsilon_n->0 with fixed class constants and initial
phases in a compact set, the actual projected occupations

    mu_n(E)=E int_0^1 1_E(t,X_t^n)dt

have a subsequence converging in total variation to an absolutely
continuous measure on `(0,1)xR^d`. The proof below retains the adapted
birth source needed for this conclusion.

## LPC2. A Gaussian sampling inequality on velocity cells

Let a source phase law at deterministic time s be convolved, after the
shear `(x,v)->(x+ell v,v)`, with a diagonal covariance

    D_(ell,n)=B(n+1)^2 diag(
                   epsilon^2(ell+h_0)^2 I, epsilon^2 I),
    h_0=C_0 epsilon^2,

where n>=d and B is a sufficiently large structural constant. This
covariance dominates the sheared BMK source covariance, as in APK,
TJK, and FCP. Denote the copied density by f_s^(ell,n).

For a lattice point v, let its half-open cell be
`C_v=v+[-epsilon/2,epsilon/2)^d`. For every u in C_v, the elementary
Gaussian shift comparison gives

    f_s^(ell,n)(x,v)<=C f_s^(ell,n,2)(x,u),             (LPC5)

where the superscript 2 doubles D_(ell,n). The shift in velocity is
at most C epsilon, while that Gaussian's velocity width is at least
c epsilon; the x argument is unchanged. Completing the square proves
the inequality with a uniform constant. The doubled covariance is
still an additional convolution of the same BMK observation.

Integrating LPC5 over C_v, summing cells, and using BMK therefore gives

    sup_(ell>=0,n>=d)
       ||f_s^(ell,n)(x,v)||_(L^p(ds dx nu_epsilon;0<s<1))<=C. (LPC6)

This is a bound on sampled Gaussian densities, not an assumption that
the actual lattice phase measure has a Lebesgue density.

## LPC3. The latest spanning actual source

At a target t>=tau_*, let L_j(t) be the index of the last coordinate-j
jump no later than t. Every L_j(t) is at least two. Set

    j_*(t)=min_j L_j(t)-1>=1,
    ell(t)=t-S_(j_*(t)).                              (LPC7)

This is the latest actual source birth after which all coordinates
have jumped before t. It is unique. The marks following that source
span the d coordinate directions. Partition the adapted population by

    m epsilon^2<=ell(t)<(m+1)epsilon^2,  m=0,1,... .   (LPC8)

Call its layer measure mu_m. Although these layers use future marks
relative to their source births, their SUM is exactly the monotone
population `1_{t>=tau_*}`. Only that sum will be used in the forward
equation.

For h=m epsilon^2<=t, consider the event that there is an actual jump
in `(t-h,t-h/2]` and a jump of EACH coordinate in `(t-h/2,t]`. On this
event, a first-half actual birth is an admissible source for the full
frame in the second half; hence the latest admissible source lies
strictly after t-h. Therefore, for m>=1,

    P(t>=tau_*, ell(t)>=m epsilon^2)
       <=exp(-d lambda m/2)+d exp(-lambda m/2).

The two terms follow from the total-rate and subchannel survival
bounds, with conditioning at the appropriate deterministic left
endpoints. Consequently the ACTUAL layer mass obeys

    ||mu_m||<=C exp(-c m),                            (LPC9)

and the layer m=0 has mass at most one. This accounts also for a long
gap between the selected source birth and the first subsequent frame
mark; a missing-coordinate estimate alone would not suffice.

## LPC4. Phase counting-density bound at a fixed source

Condition on an actual source birth with retained phase (x_0,v_0).
At age ell, suppose exactly n>=d subsequent jumps have occurred and
their coordinate directions include every axis. Their endpoint is

    X=x_0+ell v_0+sum_i(ell-s_i)w_i,
    V=v_0+sum_i w_i.

The ordered marked-event law is dominated by the product of the fixed
mark measure in LPC1 and the ordered time Lebesgue measure, with
factor epsilon^(-2n). Choose one mark from each coordinate by a rule
depending only on the mark sequence. The determinant with respect to
those d jump times is exactly epsilon^d. The other n-d times remain
ordered, with enlarged volume ell^(n-d)/(n-d)!.

The endpoint velocity is a lattice point. Dividing its probability
mass by the counting-cell weight epsilon^d gives the conditional
phase density bound

    C A^n epsilon^(-4d)
           z^(n-d)/(n-d)!,       z=ell/epsilon^2,       (LPC10)

with respect to `dx nu_epsilon(dv)`. Here the summation over all mark
sequences only supplies a fixed-base exponential A^n. A harmless
polynomial n^d can also be retained if one partitions over index
choices. Its support satisfies

    |V-v_0|<=n epsilon,
    |X-x_0-ell v_0|<=n epsilon ell.                   (LPC11)

These bounds hold at a fixed source without any independence claim
for the accepted marks.

## LPC5. Actual births, sampled Gaussian payment, and interpolation

For an upper bound on mu_m, sum over all actual source births S_j<=1
whose subsequent marks span all coordinates and whose target lag is
in LPC8. This may overcount; it dominates the unique-source layer by
positivity. Campbell's actual-source identity gives a factor at most
d Lambda epsilon^(-2) times the actual deterministic-source law. Its
postjump source velocity shifts by at most epsilon, so the rectangle
in LPC11 can be enlarged from n to n+1.

The Gaussian in LPC2 has volume scale

    (n+1)^(2d) epsilon^(4d)(z+C_0)^d.

It is bounded below by the reciprocal of this quantity throughout the
enlarged rectangle. Combine this with LPC10, the sampled L^p bound
LPC6, and the source-to-target translation `t=s+ell`. Minkowski gives
for the layer density r_m

    ||r_m||_Lp
      <=C int_m^(m+1) (z+C_0)^d
          sum_(n>=d) (n+1)^K A^n z^(n-d)/(n-d)! dz
      <=C exp(C_1 m),                                (LPC12)

for a fixed integer K. The factor epsilon^(-2) from the births cancels
the lag-band width epsilon^2. To verify the final inequality, put
j=n-d and use the polynomial Poisson-moment sum. It is also finite
at m=0; no negative power of z remains after this substitution.

Each actual layer has a density because it is dominated by the kernels
just constructed. Interpolate its L^1 mass LPC9 with LPC12. Choose
theta>0 sufficiently small that

    theta C_1<(1-theta)c,
    1/q=1-theta+theta/p.

Then q>1 and `||r_m||_Lq<=C exp(-c' m)`. Summing in L^q proves LPC3.

The first jump has mean waiting time at most epsilon^2/(d lambda).
Conditionally after that jump, the first next jump of any prescribed
coordinate has mean waiting time at most epsilon^2/lambda. The maximum
of those d waiting times is bounded by their sum. Therefore

    E tau_*<=[1/(d lambda)+d/lambda]epsilon^2,

with time-one truncation if desired. This proves LPC4.

## LPC6. Velocity cells create a small L^q horizontal flux

Fill every velocity cell with the lattice density value:

    rho_epsilon(t,x,v)=r_epsilon(t,x,v_l),  v in C_(v_l).

This is equivalently the convolution of the adapted phase measure by
`J_epsilon(v)=epsilon^(-d)1_{[-epsilon/2,epsilon/2)^d}(v)` in velocity.
It preserves its spatial marginal and its L^q norm is exactly that in
LPC3. The unfilled adapted measure has the native balance

    T mu_reg=sum_(i,j) partial_(v_i v_j)G^(ij)+J_birth,

where G is the exact positive matrix chord measure, with bounded trace
mass, and J_birth records the unique time tau_*, with mass at most one.
This follows from the jump formula for the finite flag process; the
flags never turn off after tau_*.

Convolving only in velocity gives the exact equation

    T rho_epsilon
       =sum_(i,j) partial_(v_i v_j)(G^(ij)*_v J_epsilon)
          +J_birth*_v J_epsilon+div_x B_epsilon,
    B_epsilon(t,x,v)=(v-v_l)rho_epsilon(t,x,v), v in C_(v_l). (LPC13)

The cells are disjoint up to Lebesgue-null boundaries. In particular

    |B_epsilon|<=sqrt(d)epsilon rho_epsilon/2,
    ||B_epsilon||_Lq<=C epsilon ->0.                  (LPC14)

Both the convolved chord measure and convolved birth measure retain
bounded total variation. There is no assertion that the cell-convolved
velocity is the actual transport velocity; LPC13 retains its exact
horizontal correction.

## LPC7. Strong compactness and scope

After compact localization, TSCM's inverse-divergence / velocity-Bessel
construction turns the bounded measure terms in LPC13 into full
`(t,x)` derivatives of strongly compact L^r data, for
`1<r<min(q,1+1/d)`. The horizontal term is already a full spatial
derivative of data converging strongly to zero in that L^r space,
by LPC14 and localization. The high-frequency cutoff used in TSCM is
bounded on L^r, so it preserves this convergence.

Perthame--Souganidis's compact-data averaging theorem therefore gives
strong compactness of every compactly supported velocity average of
rho_epsilon. Its spatial marginal equals the unobserved adapted
population exactly. Uniform velocity moments remove velocity cutoffs;
uniform spatial moments and time-strip mass bounds remove spacetime
cutoffs. The pre-tau_* remainder tends to zero by LPC4. These are
precisely the steps in TSCM3, and prove the asserted total-variation
compactness of the actual projected occupation.

Consequently common x-only decoder purity passes to disjoint limiting
spatial densities, as in TSCM4. A local martingale-limit overlap theorem
is a further interface, not asserted without checking it.

This result is for the coordinate lattice class LPC1. The cell argument
uses one common lattice and does not apply to arbitrary moving atomic
marks. Infinite additional smaller jumps remove the exact finite-clock
endpoint identities. The original stable-comparable nonlocal Holder
target therefore remains unresolved by this theorem.

