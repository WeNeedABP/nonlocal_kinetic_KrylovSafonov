# The single-jump decoder fails the global native source at a concrete clock

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **DSC35**.
Status: **written quantitative exclusion; independent audit requested**.

This identifies an explicit off-carrier source failure of SJD35,
`communication_two_dimensional_single_jump_decoder.md`, exact
`21d4b5d5544e53241a024fea876662a9eb2d7ad1`. It does not exclude all
other encodings or prove the target. In particular, a different field
with much finer velocity structure is outside the estimate below.

## 1. The actual smooth decoder has a velocity Lipschitz bound

Use the distance-cutoff smoothing described in SJD Section 6, with
normalized first derivatives bounded by C/rho. Its bounded clean,
forecast and sheet scores are composed only finitely many times; these
composition constants do not depend on the number of sheet pieces.

Inside a cell the coordinates are y=v/r and z=x/L-theta v/r. Their
velocity derivatives have size at most C/r. The boundary formula uses
y=v/r and x/L or x/L-y, with the same bound. The time partition does
not depend on velocity. Finally the far-exit spatial decoder does not
depend on velocity; the fixed-width velocity cutoff used to attach it
has bounded derivative. Thus the construction can, and here does, use

    sup_(t,x,v) |grad_v g_N|<=C_R/(r rho)=:D_N.             (DS1)

For 0<sigma<1 and any bounded H in [0,1] with velocity Lipschitz
constant D, every row bounded above by Lambda|w|^(-d-sigma) satisfies

    |L_k H|<=C_(d,sigma) Lambda D^sigma.                   (DS2)

Split the absolutely convergent first-difference integral at |w|=1/D
and use min(D|w|,1). This needs only the upper row bound; source/receiver
symmetry is not invoked. The case D=0 is immediate.

For fixed kappa>0 set

    H_N=exp[-kappa(1-g_N)/2],       c_kappa=exp(-kappa).

Then H_N is in [c_kappa,1], and its velocity Lipschitz constant is at
most C_kappa D_N. Consequently DS2 is uniform over all admissible
original rows at every source phase, including the off-carrier phases
used next.

## 2. A literal characteristic changes the tag across a mesh boundary

Choose an interior reset time t_j. Put a=a_1=(1/2,sqrt(2)/4), and take
the ballistic characteristic

    v=r a,       x(t)=r a (t-t_j),
    t_-=t_j-2omega,       t_+=t_j+2omega.                  (DS3)

For large N it lies strictly inside the fixed source box. At t_- the
boundary time cutoff has vanished, so the old cell formula applies.
Its invariant coordinates are exactly

    y=a,       z=-a modulo Z^2.

The old forecast plane therefore reads z+y=0, i.e. color zero. Neither
clean bump is active, because a stays a fixed distance from Z^2, and
the opposite forecast-plane bump is zero. Its higher-priority own
plane bump is one, so

    g_N(t_-,x(t_-),v)=+1.                                 (DS4)

At t_+ the new cell formula applies, with y=a and z=0. Its forecast
plane is z+y=a, i.e. color one. The same priority check gives

    g_N(t_+,x(t_+),v)=-1.                                 (DS5)

These are exact decoder values. They do not assert that this
characteristic is sampled with any positive probability by the
countermodel. The global native PDE, however, would be required to
hold at every classical source along it, or almost everywhere with
the continuous extremal inequality consequence used below.

The resulting exponential loss is

    H_N(t_+,x(t_+),v)-H_N(t_-,x(t_-),v)
                               =-(1-c_kappa).            (DS6)

## 3. Necessary source size and its divergence

Suppose some admissible row k and some nonnegative birth B satisfied
the putative native inequality

    (Y+L_k)H_N>=B-e_N                                 (DS7)

throughout the classical source region. Dropping B and using DS2 gives

    YH_N>=-e_N-C_(d,sigma,Lambda,kappa)D_N^sigma.

The right side is a constant, so this inequality also extends from an
almost-everywhere source to every point of the source interior by the
continuity of YH_N. No measurable representative of k is evaluated on
a singular curve for that extension.

Integrate on DS3 and use DS6. Necessarily

    e_N >= (1-c_kappa)/(4omega)-C D_N^sigma.                (DS8)

In SJD's scales r=Delta, rho=Delta^200 and K=C_R/r,

    D_N<=C_R Delta^(-201),
    omega=Delta rho^2/K=C_R^(-1)Delta^402,
    omega D_N^sigma<=C_R Delta^(402-201sigma)->0.          (DS9)

Thus for the fixed SJD range 0<sigma<1/1000, and indeed for every
sigma<1 in the first-difference argument,

    e_N >= c_(R,kappa)/omega -> infinity                 (DS10)

for all sufficiently large N. In particular the displayed native
fields cannot satisfy an original inequality with a vanishing
A alpha source, regardless of how the permitted measurable row is
chosen. The full positive birth only strengthens this exclusion.

## 4. What this does and does not establish

SJD's on-law small resources and high-probability maximal tag can
coexist with this very large source defect on other classical phases.
The source identity is therefore a real remaining input, rather than
a consequence of those path resources.

The calculation is tied to the declared decoder smoothing. It supplies
a concrete off-carrier characteristic and a necessary source bound,
not an assertion that every conceivable one-jump code has the same
velocity Lipschitz bound. Adding much finer velocity oscillations can
invalidate DS1 and would require a new source and law analysis. Nor
does DS10 provide an original target counterexample: its forcing has
precisely the forbidden unbounded size.
