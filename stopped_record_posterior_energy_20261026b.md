# Interior posterior energy with exit records and no exit-probability floor

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: complete auxiliary candidate; author checked, separate review
requested. The parent proposed retaining the actual exit record to remove
the exit-probability error. The author supplies a direct finite-channel
Pythagoras proof, avoiding differentiation of newborn absorbing measures.

Inputs: SCI's existing full-stable-plus-finite-residual law, DAC's exact
directional clock marking, RV1, and OPE at Git blob
`310aad6a29a8bbc1419fa1e9404291ff31287a80`. Only one fixed positive SCI
consistency cutoff is used. No limiting rough process is constructed.

## SPE1. The stopped observation and its small total information loss

Start the original SCI process Z_r=(Y_r,V_r), Y'=V, from either of two
distinct deterministic interior atoms z_i=(y_i,v_i), with equiprobable label I=i.
Use one phase kernel independent of I. Fix R with |v_i|<R and stop at

    rho=inf{r>=0: V_r not in B_R}.

Choose T and the source spatial margin so that, as long as |V|<R,
the whole spatial path up to T stays in the region where the original
classical equation and SCI consistency estimate apply. Indeed
|Y_r-y_i|<=Rr before rho. A jump exit changes velocity only and creates
no spatial overshoot. The deterministic cap T is not an exit.

The observed Markov state W_r is the live phase Z_r if r<rho. If rho<=r,
it is a permanent absorbing record containing rho, the pre- and post-exit
phases, and the full original canonical jump mark (q,theta,Gaussian
endpoint), or a distinguished nonjump-exit marker when appropriate.
It contains neither I nor any value supplied using I. In a nonjump exit
the pre/post phase is the boundary value. The unused original clock can
be continued after absorption by independent ghost marks acting as
self-loops; every annular clock count then retains its constant Poisson
intensity. This does not reveal marks to live observations.

The explicit SCI driving construction and fresh auxiliary marks give
Markov transitions for W, independent of I. Before exit the future is
determined by the live state, time, and fresh drivers; after exit the
record is unchanged. Thus I -> W_r -> W_s for r<s, and RV1 applies.

Let eta_r(W_r)=E[I|W_r] and R(r)=E eta_r(W_r)^2. On the live component
write its subprobability densities p_r,q_r and eta_r(z)=q_r(z)/p_r(z).
The entropy R includes both live and absorbed components.

APPLICATION SIGN CORRECTION (26 October 2026): the probability proofs
below use Y'=V. For the original PDE, let X be SCI's backward position,
X'=-V, and set Y=-X. Use g(t,y,v)=f(t,-y,v). In increment notation,
the original reflected kernel is Ktilde_0(t,y,v,w)=K(t,-y,v,w),
and the process kernel is Ktilde_epsilon(r,y,v,w)=
K_epsilon(t_*-r,-y,v,w). Then
g_t-v.grad_y g=L_Ktilde_0 g+h(t,-y,v), so g(t_*-r,Y_r,V_r) has drift
-h+(L_Ktilde_epsilon-L_Ktilde_0)g, with both collision operators
evaluated at the same physical time. This is exactly the SCI consistency
error. All norms, source margins and exit
records are preserved by reflection. The earlier frozen source
42e8cdb0b4034dbeb510aa53923073a3a79aae5b incorrectly wrote the
unreflected f with Y'=V in its PDE-application sentence. Its conditional
posterior proof is unchanged; the explicit reflected convention repairs
that sentence. See the separate sign/application review.

For the reflected normalized solution 0<=g<=1, suppose the stopped
near-extremal budget is

    E|I-g(t_*-(r wedge rho),Z_(r wedge rho))|<=delta,
                                                0<=r<=T. (SPE1.1)

The actual exit value, including a velocity overshoot, is retained.
NCL's original Dynkin
argument supplies this with delta equal to the initial deficit plus
T times the SCI source/consistency error. Define a deterministic
predictor from W_r by g(t_*-r,Z_r) when live and by g at the recorded
actual exit otherwise. It has precisely the error in (SPE1.1). Since I
is binary and g is [0,1]-valued, conditional-mean optimality gives

    R(0)-R(r)=E Var(I|W_r)<=delta.                       (SPE1.2)

There is NO probability-of-exit term: the observer retains an evaluable
exit endpoint. No bound on that probability is required for (SPE1.2).

## SPE2. The exact receiving support needed below

For every r>0 the killed live law has a Lebesgue density. It is strictly
positive almost everywhere on

    U_r x B_R,   U_r=union_(i=0,1) B(y_i,Rr),            (SPE2.1)

and vanishes outside that set, up to null sets. The assertion only needs
positivity, not a cutoff-uniform lower bound. Here is a constructive proof.

Absolute continuity follows by domination by the full SCI phase law,
whose density was proved in SCI2/OPE2 using the last PROPOSED event.
Every live path has |integral_0^r V_u du|<Rr, so its position lies in U_r.
The strict inequality follows because a cadlag path starting strictly
inside B_R spends a positive initial interval below a smaller speed bound.

For positivity fix one source atom and any endpoint (y,v) with
|y-y_i|<Rr and |v|<R. Choose 0<a<b<r, with a close to zero and b close
to r, so that

    w=(y-y_i-a v_i-(r-b)v)/(b-a)

lies strictly inside B_R. A two-jump velocity path v_i -> w -> v then
stays in B_R and has the desired endpoint. For almost every target,
w-v_i and v-w can both be chosen nonzero; the exceptional simultaneous
degenerate target (y_i+r v_i,v_i) is a null set and is irrelevant to
almost-everywhere positivity. Alternatively a preliminary interior
excursion removes this isolated degeneracy.

Reserve two nonzero jumps of the additive lambda-stable baseline in
small disjoint time windows around a,b and small vector neighborhoods
around w-v_i,v-w. Choose their sizes bounded below by rho_0>0. Require
no other baseline jump of size >rho_0 and no residual PROPOSAL before r.
These are independent positive-probability finite-Poisson events.
The remaining symmetric jumps of size <=rho_0 form a square-integrable
martingale with expected supremum squared <=C r rho_0^(2-sigma).
Decrease rho_0, below the reserved jump neighborhoods, until the event
of a sufficiently small supremum has positive probability. On it the
entire velocity path remains a fixed distance inside B_R.

Conditional on these remaining small jumps and on the two selected
times a',b', the phase endpoint is an affine function of the two selected
vector increments. Its determinant in R^(2d) has magnitude
(b'-a')^d>0. Their stable jump densities are strictly positive in the
chosen neighborhoods. For sufficiently small windows, neighborhoods,
and remaining-path deviation, the inverse image of every endpoint in a
fixed neighborhood of (y,v) stays inside those neighborhoods. The
restricted endpoint law therefore has a strictly positive density there.
A countable cover proves (SPE2.1), up to the noted null targets.

Consequently any finite velocity-jump channel restricted to source and
receiver velocities in B_R maps p_r dz to a measure absolutely continuous
with respect to p_r dz: it keeps y in U_r and has a velocity density.
This is the precise receiving-version statement used below. It does not
claim any bound on the resulting Radon--Nikodym derivative.

## SPE3. Killed short-time continuity and a finite annular channel

Write S^L_(r,s) for the live-to-live, hence substochastic, transition.
It preserves L1 densities and is strongly continuous for one fixed L1
input supported in D=R^d x B_R as s-r decreases to zero, uniformly in r.
To check this, compare with the full transition and subtract paths that
exit in the short interval. Split the input into dist(v,partial B_R)>a
and its boundary layer. The boundary-layer mass tends to zero as a
decreases to zero. On the interior part the stable maximal estimate
makes the exit probability tend uniformly to zero with elapsed time.
The full SCI transition is L1 strongly continuous by OPE2.2. These
statements also apply to signed inputs by domination by their absolute
values. In particular p_(r+d),q_(r+d) converge in L1 to p_r,q_r.

Fix a clock annulus A=[a,b], 0<a<b<infinity, with all directions. Its
rate lambda_A is deterministic and finite. Normalize the no-A-event
transition on the full absorbing state as in OPE3; restrict its source
and receiver to the live component and call the result Q^L. It is a
substochastic L1 contraction and obeys

    ||Q^L_(r,r+d)-S^L_(r,r+d)||_(L1->L1)<=2lambda_A d.

Hence it has the same short-time strong continuity. Let M^L_r be the
one-A-event endpoint channel restricted to both velocities in B_R.
Its density K_A(r,z,w)/lambda_A is restricted by v+w in B_R, and its
L1 operator is a strongly measurable contraction. SPE2 gives

    (M^L_r)^*(p_r dz) << p_r dz.                         (SPE3.1)

All positivity and continuity constants may depend on the fixed SCI
cutoff. The final information inequality has constant one.

## SPE4. Direct Pythagoras restriction, with no dead-measure derivative

Fix a positive time r and write p=p_r and eta=eta_r on the live part.
The exact Markov identity on the FULL absorbing state is

    R(r)-R(r+d)
      =E|eta_r(W_r)-eta_(r+d)(W_(r+d))|^2.              (SPE4.1)

Restrict this nonnegative expectation to paths starting live, having
exactly one A event in (r,r+d], and ending live. Attach the three initial
source labels 1,eta,eta^2 to those paths. Their normalized endpoint
densities are respectively

    (a_d,b_d,c_d)=(1/d)int_r^(r+d)
      (Q^L_(u,r+d))^*(M^L_u)^*(Q^L_(r,u))^*
                                      (p,p eta,p eta^2) du. (SPE4.2)

They satisfy 0<=b_d,c_d<=a_d and int a_d<=1. The unnormalized event
weight outside (SPE4.2) is lambda_A d exp(-lambda_A d). This formula
automatically excludes every exit before, at, or after the chosen jump.
It invokes no first variation on the absorbing record and no cancellation
between live and newly-dead entropy.

At the common full-measure set of Bochner Lebesgue times used in OPE4,
short-time continuity and the countable dense-set argument give

    (a_d,b_d,c_d)->(a,b,c)
       =(M^L_r)^*(p,p eta,p eta^2) in L1.                (SPE4.3)

Since p_(r+d),q_(r+d)->p_r,q_r in L1, the live receiving posterior
eta_(r+d) converges in measure to eta_r on {p_r>0}; every sequence has
a further almost-everywhere subsequence there. By (SPE3.1), a dz is
absolutely continuous with respect to p_r dz. Boundedness of all ratios
and the L1 convergence in (SPE4.3) therefore imply

    int[c_d-2 eta_(r+d)b_d+eta_(r+d)^2 a_d]
           ->int[c-2 eta b+eta^2 a]
           =int p(z) M^L_r(z,dz')|eta(z)-eta(z')|^2.    (SPE4.4)

For example replace a_d,b_d,c_d by a,b,c at an L1 error tending to zero,
then use bounded convergence in the finite measure a dz. Subsequence
uniqueness supplies the full limit. This resolves both the denominator
and receiver-version issues without differentiating any ratio.

Combining (SPE4.1)--(SPE4.4) gives

    liminf_(d down to0) [R(r)-R(r+d)]/d
      >=int_D p_r(z)int_(v+w in B_R)
                    K_A(r,z,w)|eta_r(z+(0,w))-eta_r(z)|^2 dw dz.
                                                               (SPE4.5)

The record entropy may have additional nonnegative loss. It cannot
invalidate this lower bound because only a nonnegative subset of the
exact square in (SPE4.1) was kept.

## SPE5. Integrate and exhaust on the same stopped law

R is nonincreasing, so its BV loss has a nonnegative singular part.
At almost every derivative time, (SPE4.5) bounds its absolutely continuous
loss density from below by the annular interior energy. Integration gives

    int_s^t dr int_D p_r(z)int_(v+w in B_R)
          K_A(r,z,w)|eta_r(z+(0,w))-eta_r(z)|^2 dw dz
                                         <=R(s)-R(t).   (SPE5.1)

No absolute continuity of R is assumed. Take A_n=[1/n,n], n>=2.
The original p_r,eta_r and absorbing state remain fixed. Monotone
exhaustion of their actual directional-clock kernels yields

    int_0^T dr int_D p_r(z)int_(v+w in B_R)
          K(r,z,w)|eta_r(z+(0,w))-eta_r(z)|^2 dw dz
                                         <=R(0)-R(T)<=delta. (SPE5.2)

The initial time follows by monotonicity and s decreasing to zero;
singular initial atoms cause no difficulty. The constant is exactly one,
uniform in the SCI consistency cutoff. The jump kernel is the full
original SCI kernel, including its infinite stable activity.

This is an INTERIOR receiving energy: exit jumps carry no positive
contribution because the absorbing record intentionally preserves the
prestate information. RV3's velocity-fiber estimate applies on balls
strictly inside B_R using the canonical live posterior. The live law
has subprobability mass; no survival normalization is performed.

The result removes the former O(T) exit-probability floor from this
posterior-energy budget. It does not supply spatial overlap, does not
make a phase-only unrecorded posterior enjoy the same bound, and does
not bound the total energy of jumps into the absorbing record by a
positive lower-elliptic form. The exact target remains unresolved.
