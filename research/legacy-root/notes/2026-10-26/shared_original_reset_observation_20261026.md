# A shared original reset pays both observed solution labels

Date: 2026-10-26. Author: `/root/independent_route`.
Status: written auxiliary candidate; author checked, independent audit requested.
The signed spatial upper comparison and unrestricted target remain unresolved.

The observation here is a common jump already contained in BOTH original
marginal kernels. It is not an additional observation reset of one coordinate.
Both terminal velocities therefore equal the same U, and both terminal
solution labels are paid directly by their actual stopped comparisons.
This removes the square-root receiving-energy error in FWP's observation.
The price is a coupled original reference law; its construction and use
are explicit below, and no independent-product identity is imported.

## SOR1. A common receiving channel separated from all small increments

Use the OCG/FWP source geometry, e=1/1024, fixed preparation endpoint G,
observation length H_*=r_0, T_star=65r_0, and the common comparison stop
before either |X_i| or |V_i| reaches 3/4. Let

    B=B_(1/2),
    D(v_0,v_1)=B \ (closed B_(2e)(v_0) union closed B_(2e)(v_1)),
    H_(v_0,v_1)(u)=1_D(u)/|D|.

The two deleted balls have total volume at most 2(4e)^d |B|<|B|/2.
Thus |D|>=|B|/2, H<=2/|B|, and H is a Borel probability density,
even when the source velocities range arbitrarily. At an alive source,
every receiving displacement has size at most 5/4 and, on the support
of H, both displacements have size strictly larger than 2e.

Set kappa_0=lambda(5/4)^(-d-sigma), and fix

    q=kappa_0 |B|/8>0.

During [G,G+H_*] define the common receiving density j_c(u)=qH(u).
Before the comparison stop,

    0<=j_c(u)<=kappa_0/4<=K_i(t,x_i,v_i,u)/4.         (SOR1.1)

Outside that interval put j_c=0. At a common event both coordinates jump
simultaneously to the SAME U sampled with density H at the pre-event
pair state. The common clock has constant total rate q while active;
its mark distribution, but not its total rate, depends on the pair.

The first-only and second-only ORIGINAL channels are respectively

    K_0(t,x_0,v_0,u)-j_c(u),
    K_1(t,x_1,v_1,u)-j_c(u).                        (SOR1.2)

Adding back the common channel gives each marginal exactly its original
kernel K_i. Each residual is at least 3K_i/4 and equals K_i on every
increment |u-v_i|<=2e. Its large-increment part need not be even; that
part is treated as finite uncompensated jumps throughout.

## SOR2. Explicit joint original and controlled laws

For a target classical solution, first use SCI's approximation K_epsilon,
which equals lambda|w|^(-d-sigma) below epsilon and retains the exact
original stable bounds. Fix epsilon<e. All constructions below use this
actual approximating kernel; write K for it to simplify notation.

One explicit joint construction uses independent additive symmetric
lambda-stable velocity noise restricted to |w|<epsilon in each coordinate.
Independently supply finite upper proposal clocks of intensity
Lambda 1_{|w|>=epsilon}|w|^(-d-sigma)dw in each coordinate. Accept their
first-only/second-only updates with probability (K_i-j_c)/(Lambda nu),
where j_c is written as a receiving density. This probability is between
zero and one and below epsilon j_c vanishes. Independently supply the
rate-q common clock in the fixed observation window, and sample its
receiving mark from the Borel density H using fresh independent uniform
input marks. Turn the common channel off outside the comparison source
region so the global extension remains nonnegative. Stop at its first active event,
at the first domain exit, or at G+H_*, whichever occurs first. Beyond
the comparison region use any bounded Borel extension compatible with
the preceding nonnegativity; only pre-stop sources matter.

There are finitely many non-additive proposals for each fixed epsilon.
Their acceptance/update rules may depend on the whole pair state and
past, and are measurable. Thus interlacing constructs a nonexplosive
actual joint law P^c, with X_i'=-V_i and the channel compensators above.
It does not use a raw limiting measurable-generator martingale problem.

For qualitative occupation absolute continuity, the truncated additive
velocity characteristic exponent is bounded below by

    c lambda |eta|^sigma-C lambda epsilon^(-sigma).

Indeed its difference from the full stable exponent is a finite tail
integral. Integration along the kinetic affine Fourier trajectory gives
an integrable joint characteristic function for every fixed positive
elapsed time. The independent additive pair therefore has a joint kinetic
density. For this argument first continue the globally extended process
without freezing at the comparison stop, and restrict its occupation
afterward. Condition on the complete finite proposal schedules and all
their INDEPENDENT INPUT marks, including the common schedule and its
uniform sampling inputs. Do not condition on realized state-dependent
receiving values or acceptance decisions. After their last proposed
time the remaining additive increment is independent and has positive
elapsed duration. Mixing gives fixed-positive-time and hence occupation
absolute continuity for the unrestricted continuation. Stopping only
restricts its pre-stop occupation; no terminal density at a stopping
time is asserted.

Now add precisely OCG's preliminary and FWP's maintenance resets to
coordinate 0, with no additional observation reset. Call the resulting
actual law Q_l^c. They have finite bounded rates and bounded total count
for each fixed l; direct interlacing gives the same explicit construction.
The full marginal ORIGINAL noise, including the common channel, continues
to have compensator K_i. Coordinate 1 has no added marginal generator.
All essential-norm and exact exterior-value comparisons consequently
follow by the same occupation and separated-receiver arguments as SCI.

There is no assertion that P^c is a product law, nor that conditioning
on the complete second path leaves the first driving law unchanged.
Only the actual joint construction and its marginal test generators are
used below. In particular the common jumps are included in all original
marginal optional and square identities.

## SOR3. Geometry before the observation jump

Define an auxiliary residual law R_l^- through the entire interval
[0,G+H_*]: keep the preparation and maintenance controls of coordinate 0,
keep the residual original channels K_i-j_c, and omit the common clock.
This auxiliary law is used ONLY for the geometric probability calculation.
It is not claimed to have the original PDE marginal generators.

All preparation occurs before G, so its original kernels are unchanged.
During maintenance the residual kernels agree with the original even
kernels on |w|<=e and their tails are bounded above by the same original
stable tails. Therefore the compensated small-jump martingales and their
quadratic bounds in FWP3 are unchanged; large residual jumps are finite
uncompensated jumps, and their absence has the same upper failure bound.
No erroneous evenness assertion for the whole residual kernel is needed.

The FWP proof uses exactly these small martingale bounds, absence of large
jumps, fixed reset clocks, and deterministic transport. Consequently its
same good event under R_l^- has probability at least 11/16 and implies

    no exit,    |X_0(r)-X_1(r)|<l
                   for every r in [G,G+H_*].        (SOR3.1)

Independently sample the first rate-q common-clock event theta in this
window. Up to that event, the actual Q_l^c path has exactly the residual
law R_l^-. At theta draw U from H and stop, retaining both jumps. The
event is successful when theta occurs before exit and |Y(theta)|<l.
Positions are continuous across the common jump, and U lies in B_(1/2),
so a success remains inside the velocity comparison region. By the
constant-rate Cox formula and SOR3.1,

    Q_l^c(success)>=(11/16)(1-exp(-qH_*))=:c_c>0.   (SOR3.2)

The common observation jump itself is NOT included in the residual
good-noise event requiring absence of large jumps. It is a terminal jump
of the actual law and is retained in every terminal PDE comparison.
This distinction is necessary: its two increments exceed 2e.

Thus the successful record is

    (S,X_0(theta),X_1(theta),U),    S=t_star-theta,

with a common physical clock, |X_0-X_1|<l, and actual post-jump velocities
V_0(theta)=V_1(theta)=U. Its clock lies in the fixed positive-length
interval, and its conditional U density is bounded by 2/|B_(1/2)|.

## SOR4. The SCT argument on a coupled original reference

Here is the precise modest extension of SCT1--4 that is needed. An original
joint process may have any marked jump measure N with predictable kernel
mathcal K on its joint jump space. A physical-state test Z in [0,B]
is a nonnegative supermartingale for that original joint generator. Add
a finite-rate marked kernel mathcal j<=M mathcal K until its first added
tag. Before that tag the controlled joint process is the original process
killed at its added total rate. In SCT1's proof the expected number of
original first-crossing jumps is still at most one and its compensator
is exactly mathcal K. Replacing mathcal j by M mathcal K therefore gives
the identical bound

    Q(Z_theta>=a)<=min(1,(1+M)Z_0/a),
    E_Q Z_theta<=B Psi((1+M)Z_0/B),

where Psi(z)=z(1+log(1/z)) for 0<z<=1 and equals one for z>=1.
Neither argument uses independence of the original coordinates. The
scheduled/count recursion and original square identities in SCT3--4
also apply to this same joint generator. In the square identity, Gamma
is the original joint jump-square form of this particular physical test.

For P^c the jump space has three disjoint channels: first-only jumps,
second-only jumps, and common jumps. The added steering density occupies
only the first-only channel. By SOR1.1,

    j_steer/(K_0-j_c)<= (4/3) j_steer/K_0
                                      <=2 j_steer/K_0.       (SOR4.1)

It is zero on the other two original channels. Thus it is dominated as
a JOINT jump measure, not just as an informal marginal density.
For g_0=f at coordinate 0, the original joint generator on g_0 is its
original kinetic generator, including the common jumps. The test
Z_r=g_0(r)+eta(T_star-r) is therefore the same supermartingale as in SCT.
This checks every changed hypothesis for applying the first-crossing
transfer on the coupled reference.

Let delta=epsilon_gap+eta T_star in (0,1), L=log(1/delta), and choose
l=L^(-a) with fixed 0<a<1. The total number of preliminary/maintenance
added tags is at most C/l. The aggregate steering ratio to the first-only
original channel is polynomial in 1/l, as in RTC/SCT, with at most the
fixed factor two in SOR4.1. Hence SCT3--4 give

    E_(Q_l^c) g_0(tau)<=exp[-L+o(L)],
    E_(Q_l^c) int_0^tau Gamma_(original+added)(g_0)dr
                                      <=exp[-L+o(L)].       (SOR4.2)

Here tau includes the common original observation jump or the actual
failure exit, and eta T_star<=delta. At the common event only original
channels act; it is not charged as an added tag in the count.

## SOR5. Linear high-gap payment and signed separation

The original joint generator acting on g_1=1-f at coordinate 1 is its
unchanged original kinetic generator under Q_l^c. The coordinate-0
steering jumps do not change g_1 at all. Consequently the actual joint
optional comparison, including the common observation jump and failure
overshoots, gives

    E_(Q_l^c) g_1(tau)<=delta.                       (SOR5.1)

No conditional-entire-path likelihood identity is used. On success both
terminal velocities are U, so directly

    E_(Q_l^c)[1_success
           {f(S,X_1(theta),U)-f(S,X_0(theta),U)}]
       >=c_c-exp[-L+o(L)]-delta.                    (SOR5.2)

There is no receiving-value substitution in this line and therefore no
square-root energy error. Both labels are actual post-jump test values.
The fixed success probability can be small, but is positive and depends
only on the structural parameters; it is independent of l, delta, the
kernel, and the individual classical solution.

The observation law also has a bounded physical-time/receiving-velocity
density after forgetting positions: its compensator is bounded by
q times 2/|B_(1/2)| over the fixed time interval. This assertion concerns
only that marginal, not a uniform density in positions or a conditional
uniform time law given the successful geometry.

## SOR6. Scope, parameter order, and the remaining obligation

All original marginal stable noise is retained in the ACTUAL P^c and
Q_l^c laws. The auxiliary R_l^- removes the common channel solely to
compute the first-common-event geometry; it is never used for a PDE gap
or energy bound. The asymmetric large residual channels are handled
without inventing a small-jump drift. The common observation belongs
to the original generators, and the added controls remain one-coordinate
preparation/maintenance resets.

For the original classical PDE, prescribe a positive delta bound with
consistency allowance, choose l, and then choose epsilon<e so SCI's
compact small-jump replacement error fits that allowance. The occupation
and exact exterior-value arguments of SOR2 justify the actual tests for
this individual epsilon. All probability, ratio and rate constants are
uniform in it. No limiting rough stochastic process is required.

This produces a sharper lower comparison for the SAME common-clock,
common-U spatial record. The missing upper estimate remains

    E_(Q_l^c)[1_success
           {f(S,X_1,U)-f(S,X_0,U)}] ->0.

Neither actual proximity nor the improved error rate proves this upper
bound for arbitrary target coefficients. No solution of the full Holder
problem, uniform spatial translation regularity, or infinite-tag exact
meeting is claimed.

## Sources inspected

Complete OCG and FWP geometry and their relevant probability/ratio proofs;
complete SCI actual classical interface and its separate audit; complete
SCT first-crossing theorem at frozen blob
`dbcf1cf2d2c66c96b5ee5a4b9eb797e272f1f053`, and its independent audit.
The changed coupled-reference first-crossing interface is reconstructed
in SOR4. The geometry author separately checked that FWP uses only the
unchanged small even part and the residual large-jump upper bounds.
