# A direct common calendar law for the globally capped native pair

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **DCC35**.
Status: **proved finite-stage source-law construction; independent audit requested**.

The capped pair permits a common pointwise source, without a residual
clock or a held-row splitting error. A constant full stable background
plus finitely many annular jump proposals constructs the law directly.
Both native cap heights have a structural upper drift and a full paired
curvature reserve on this SAME conservative calendar law.

## 1. Exact input and ancestry

Use GCP35,
`communication_global_capped_native_pair_and_soft_killing.md`, exact
**37236ccd745edc8334a58a80269949704ba4821a**, audited at
**04ac8f9f3e409dfe538f0b01737dd10fc2b86838**. The exterior cap/common
row idea was proposed by `/root`; the direct annular selector below was
proposed by this author and developed after discussion with `/root`.

GCP supplies two complete globally nonnegative bounded classical fields
f_0,f_1 on 0<=t<=T and all phase space, with a common plateau H>0. At
every phase at least one field equals its GLOBAL maximum H. Each field
is equal to H outside one compact phase set. With

    Y=partial_t+v.grad_x,
    nu(dw)=|w|^(-d-sigma)dw,
    P_i=(1/2)int(delta_w^2 f_i)_+nu(dw),
    N_i=(1/2)int(delta_w^2 f_i)_-nu(dw),
    J_i=P_i+N_i,

the complete pointwise extremal sources obey

    Yf_i+lambda P_i-Lambda N_i<=C_cap.               (D1)

Here C_cap is structural after GCP's native parameter order. These are
the caps of the original native heights, not contact envelopes. The
pointwise inequality was obtained from the original SAME-row source,
with every receiving tail retained and a valid continuous-extremal
repair if the source was initially only almost everywhere.

Fix structural constants

    0<a<lambda,       b>Lambda,
    delta=min(lambda-a,b-Lambda,a)>0.                (D2)

For example a=lambda/2 and b=Lambda+lambda/2 are allowed. This enlarges
the original ellipticity interval in a declared structural way. We do
not assert that the constructed row is the original PDE coefficient.

The finite-annulus realization has the same elementary thinning basis
as VFI35, `challenge_vertical_to_joint_finite_annulus_reconstruction.md`,
**f3cc11e7cdbff67366bd26da8b29af7d175b3178**, audited at
**dd484c751dcfde239d29448e180ffa9208a5896b**. Unlike IPB, no limiting
alternation of physical and paused motions is used here.

## 2. Why the two fields admit one selector

If f_i(t,x,v)=H, then Yf_i=0 and delta_w^2 f_i<=0 for every w. It
follows that at every phase and every mark AT MOST ONE of the two
paired increments can be positive. More particularly, if f_i<H, the
other field is at its global maximum and all of its paired increments
are nonpositive.

The formal complete selector

    q_0(z,w)=a if delta_w^2 f_0(z)>0 or delta_w^2 f_1(z)>0,
             b otherwise                                      (D3)

is even in w and belongs to [a,b]. For an active field f_i it realizes
exactly a P_i-b N_i. For an inactive field it may choose the smaller
row at some negative marks, but still L_(q_0)f_i<=-a N_i. Thus BOTH
fields obey

    (Y+L_(q_0))f_i+delta J_i<=C_cap.                (D4)

This calculation uses the actual source phase and the full paired
receiving increments. It does not require source-receiver symmetry.
We next implement an arbitrarily accurate version of D4 with a finite
state-dependent jump rate on top of a constant full stable background.

## 3. Finite annular control and optional smooth source dependence

At the fixed classical stage, the cap fields have uniformly bounded
velocity Hessians, since they are constant outside a compact phase set.
They are bounded by H globally. Hence, uniformly in t,x,v,

    (1/2)int_(|w|<=rho) |delta_w^2 f_i|nu(dw)
                            <=C ||D_v^2 f_i||_infinity rho^(2-sigma),
    (1/2)int_(|w|>=R) |delta_w^2 f_i|nu(dw)
                            <=C H R^(-sigma).       (D5)

Given any e>0, choose 0<rho<R<infinity so that (b-a) times the sum of
the two quantities in D5 is at most e/3 for each field. The choices may
depend on the fixed native classical stage; the final drift constants
will not depend on their values.

One may simply use q_0 on rho<|w|<R and the constant a outside. On an
active field the discrepancy from D4 is exactly

    (b-a)(1/2)int_(|w|<=rho or |w|>=R)
                                           (delta_w^2 f_i)_-nu,

which is bounded by e/3. At an inactive maximum, ANY row in [a,b]
still gives (Y+L_q)f_i<=-a N_i. Thus this Borel annular control already
implements the desired pointwise source with a small error.

For a smooth source-dependent row, take a fixed smooth nonincreasing
theta with values in [0,1], theta(u)=1 for u<=0 and theta(u)=0 for
u>=1. Put m(w)=min(|w|^2,1), and on the chosen annulus define

    q_epsilon(z,w)
       =a+(b-a)theta(delta_w^2 f_0(z)/(epsilon m(w)))
                   theta(delta_w^2 f_1(z)/(epsilon m(w))).        (D6)

Outside the annulus set q_epsilon=a. The product is important: if one
field is inactive, its factor equals one. Negative paired increments of
the active field receive b exactly; positive increments receive an
excess over a only when they are at most epsilon m(w). Thus the further
generator error is at most

    C(b-a)epsilon int min(|w|^2,1)nu(dw),             (D7)

which can be made at most e/3, uniformly in the source. All rows remain
even, with the exact full constant a-stable background.

On the fixed annulus the source map in D6 is uniformly continuous in
(t,x,v), uniformly in w. Outside a compact phase set both factors are
identically one. Extend its time dependence continuously beyond the two
endpoints by freezing endpoint values, and convolve ONLY in the source
variables with a smooth nonnegative approximate identity. The result
q^e remains in [a,b] and even in w, is smooth in (t,x,v), and still equals
a outside the annulus. The coefficient perturbation can be chosen so
small that

    sup_z (1/2)int_(rho<|w|<R)
                      |q^e-q_epsilon| |delta_w^2 f_i|nu <= e/3.   (D8)

This follows either from uniform convergence on the fixed annulus or
from its finite rate and |delta_w^2 f_i|<=4H. The extension outside the
time strip is only used to approximate the coefficients; no source
inequality is evaluated at those auxiliary times.

Combining D4--D8 gives the global pointwise inequalities

    (Y+L_(q^e))f_i+delta J_i<=C_cap+e,
    a<=q^e(z,w)=q^e(z,-w)<=b,
    q^e(z,w)=a for w outside the finite annulus.      (D9)

In particular the state-dependent part of the actual jump rate is
finite. The cutoffs restrict only the CONTROL over the coefficient;
they do not remove any small or large jumps from the actual law.

## 4. Exact conservative Markov construction

Let S_t be a symmetric d-dimensional stable Levy process with Levy
measure a nu(dw). Independently generate Poisson proposals with intensity

    (b-a)1_(rho<|w|<R)nu(dw)dt du,
    0<=u<=1.

This is a finite proposal rate. Start at the actual tagged phase and
evolve with dV=dS and dX=Vdt between proposals. At a proposal (t,w,u),
accept the additional velocity jump w precisely when

    u <= [q^e(t,X_(t-),V_(t-),w)-a]/(b-a).          (D10)

The pre-jump state is used. There are finitely many proposals on every
bounded time interval, so this recursion defines the process pathwise.
Its complete generator is exactly Y+L_(q^e), with symmetric-truncation
drift zero. Between proposals the source-independent stable background
is never suppressed. Position is continuous and calendar time always
advances at speed one. The process is conservative for all 0<=t<=T.

This is one common time-inhomogeneous Markov law. Its acceptance rule
contains both fields but not the immutable entrance color. No auxiliary
clock, held coefficient row, future observation length, or rough-law
existence theorem is required. Source smoothing in section 3 is optional
for this construction; the finite-rate recursion also works for the
unsmoothed Borel annular selector.

## 5. Exact complete-height and native-feature ledgers

Write C_e=C_cap+e. At every bounded actual stopping time tau<=T,
Dynkin's formula and D9 give

    E f_i(Z_tau)+delta E int_0^tau J_i(Z_t)dt
                              <=E f_i(Z_0)+C_e E tau.             (D11)

The ordinary source-valid cap is evaluated at every actual receiver,
including any arbitrarily large jump. Because f_i is globally bounded
and its small-mark derivatives are bounded, the true full-tail Dynkin
passage is direct. There is no cemetery replacement or omitted terminal
receiver. The law itself is never stopped at a height or phase exit.

The upper drift in D9 also bounds its positive part by C_e. With
A=Y+L_(q^e), nonnegativity of f_i and Dynkin therefore imply

    E int_0^T (Af_i)_-dt<=E f_i(Z_0)+C_e T,
    E int_0^T |Af_i|dt<=E f_i(Z_0)+2C_e T.           (D12)

Since |L_(q^e)f_i|<=b J_i, we obtain the structural full-action estimate

    E int_0^T [P_i+N_i+|Yf_i|]dt
                              <=C[E f_i(Z_0)+C_e T].              (D13)

For G_i=exp(-s f_i), s>0, the exact chain formula is

    A G_i=-s G_i A f_i+B_i,
    B_i=int[G_i'-G_i+sG_i(f_i'-f_i)]q^e nu >=0.

Using G_i<=1 and (Af_i)_+<=C_e yields

    E int_0^T B_i dt<=s[E f_i(Z_0)+C_e T],
    E int_0^T Gamma_(q^e)(G_i)dt
                                <=4s[E f_i(Z_0)+C_e T].           (D14)

The elementary convex exponential inequality gives the factor four in
the second line. All tails and all arbitrarily small marks are included.
By a<=q^e, every comparison row k in [lambda,Lambda] is bounded above
by (Lambda/a)q^e on these nonnegative receiving integrands. Paired
curvature and the material derivative satisfy, using the unit-row
convex remainder,

    P_(G_i)+N_(G_i)<=s J_i+B_i/a,
    |YG_i|<=s|Yf_i|.

Thus the corresponding full original-row feature energies, paired
curvatures and absolute material action are O(s) on this actual law.
In the native parameterization s=alpha/2 and the own birth is o(1),
these are O(alpha) with structural constants. They concern the capped
fields; outside their identity region no claim about the original
uncapped height is substituted.

Also D11 gives the maximal own-height estimate

    P(sup_(t<=T) f_i(Z_t)>=L)
                       <=[E f_i(Z_0)+C_e T]/L,       (D15)

for 0<L<H, by the first actual crossing and its true receiver. The
global source remains valid after that crossing even though D15 uses
the crossing time for its proof.

## 6. Native order, entropy interface, and unresolved comparison

Take the GCP cap/source-box/classical parameters first. Then choose the
annulus, epsilon and optional source smoothing at that fixed stage to
make e as small as prescribed. All coefficient bounds a,b, the reserve
delta and the source C_e remain structural. Only the finite proposal
rate and coefficient derivatives may depend on that stage. No uniform
annulus or source modulus is asserted.

At low unscaled heights inside the cap's identity region, the capped
height equals the original height plus the nonnegative exterior barrier.
Thus low capped height implies low original height there. GCP's common
classifier has expected own error O(alpha) on this conservative law by
D11. Both the full path and all physical calendar slices are now actual
ones for a single common row q^e.

Bounded physical-calendar hazards can be attached to the two colors
while the base continues. The base and colored projected phase rows in
this direct Markov construction are literally the SAME q^e. In any
event IBC35, `communication_independent_base_three_slot_gaussian_clock.md`,
**31418d02df319ece6ac9cfbb29cd2e6f5697a258**, audited at
**7f277de28fcf5e9bfcdd634a94c2cdc1057502e6**, allows even separate rows.
Its exact current gives

    dE_p >=[nonnegative Fisher]
                         -[p Gamma_* /(T-t)+2pr]E_p dt.           (D16)

The remaining issue is the native fine face at the singular terminal
clock, or another genuine communication argument using this global
pointwise source. Approximate classification by itself does not make
the fine face zero. Bounded hazards do not provide a terminal residence
buffer without proof. DCC removes the auxiliary-calendar and averaged
source issues; it does not claim a solution of the unrestricted target.
