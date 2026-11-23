# No terminal mass on velocity graphs at the critical kinetic spatial exponent

Date: 2026-10-30.
Core endpoint idea: /root. Support construction and proof: /root/scalar_defect.
Status: complete auxiliary theorem; independent reconstruction requested.
The result extends TNG's zero-mass conclusion to the critical exponent.
It does not establish regularity of an arbitrary measurable conditional
velocity graph and does not close the unrestricted Holder target.

## CEG0. Exact sources and conventions

Sources inspected in full:

- terminal_nonlinear_graph_bound.md (TNG),
  fcf2fc5957e6124e56b687d773763916b551e28f.
- support_audit.md (SA),
  36ed78a5a5941e30b9e6f629a0c208dda7858951.
- one_coordinate_geometric_steering_20261026.md (OCG),
  0d7cdbfeb77664d6d9e3ed111b870007e93ef84b.
- steering_likelihood_rates_20261026.md (SLR),
  d263c16848ce7fe5350c42a29ea1678e6433c9bc.

TNG proves a power tube estimate for spatial Holder exponent strictly
larger than 1/(1+sigma), and states no estimate at equality. SA supplies
a fully audited finite-intensity change-of-measure support argument,
including zero intensity ratios and the exact drift convention.
The two-jump specialization below is written out independently.

Fix d>=1, 0<sigma<2 and 0<b<=B<infinity. Let an already constructed
actual conservative kinetic law satisfy

    X_t=X_0+int_0^t V_s ds,

with continuous X and cadlag V, no continuous velocity martingale,
zero symmetric-truncation velocity drift, and predictable compensator

    k_t(w)|w|^(-d-sigma)dw dt,
    b<=k_t(w)<=B,       k_t(w)=k_t(-w).               (CEG0.1)

The coefficient may depend on the entire past. No Markov uniqueness or
existence theorem for general measurable kernels is assumed. The law
may start at any probability distribution; no moment is required.
The filtration has the usual conditions.

## CEG1. Main theorem

Put gamma=1/(1+sigma), and fix a deterministic unit vector e in R^d.
Let g(t,x) be a deterministic real-valued Borel function such that for
each time t under consideration, g(t,.) is locally gamma-Holder with
a finite constant on every compact spatial ball. No regularity in time
is imposed.

Then at EVERY such deterministic t>0,

    P(e dot V_t=g(t,X_t))=0.                         (CEG1.1)

Consequently, if the spatial hypothesis holds for almost every t,

    E int_0^T 1_{e dot V_t=g(t,X_t)}dt=0.            (CEG1.2)

The same conclusion holds for a Borel deterministic unit vector e(t),
by applying the fixed-time assertion separately. A full vector graph
V=g_vector(t,X) is excluded whenever one scalar projection of that graph
has the stated spatial regularity.

The constants used in the proof can depend arbitrarily on the finite
Holder constant. This theorem supplies zero graph mass at the endpoint,
not the power-law tube modulus proved by TNG above the endpoint.

## CEG2. A uniform conditional terminal open-box lemma

For every 0<r<1/20 there is p_r>0, depending only on r and the stable
parameters, such that every normalized actual law satisfying (CEG0.1)
on [0,1], started at (X_0,V_0)=(0,0), obeys

    P(|X_1|<r, |V_1-B_0|<r | F_0)>=p_r             (CEG2.1)

for B_0 equal to e or -e, including an F_0-measurable choice of that
sign. Conditional normalization from a later deterministic starting
time is permitted. The proof is uniform over the retained past and
over all predictable coefficients.

Here and below B_0 denotes the target vector, not the ellipticity
upper bound B.

### CEG2a. Two jump skeletons and a deterministic auxiliary intensity

Let u_1=1/3 and u_2=2/3. The nominal increments

    j_1=-B_0,        j_2=2B_0

give terminal velocity B_0 and terminal position

    (1-u_1)j_1+(1-u_2)j_2=0.                        (CEG2.2)

Choose small disjoint time windows J_1,J_2 about u_1,u_2, each of
width comparable to r, and mark-ball radius rho comparable to r.
Choose their fixed small proportionality constants so that every
skeleton with

    s_i in J_i,     |w_i-j_i|<rho

has terminal errors less than r/3 in both position and velocity.
For example the position error is bounded by a fixed multiple of
rho+|s_1-u_1|+|s_2-u_2|. All relevant marks stay between 1/2 and 3.

Define a deterministic EVEN large-jump intensity Q(s,w)dw ds as follows.
On J_1 its total integrated intensity is one and its mark law is the
equal mixture of the uniform distributions on B(e,rho), B(-e,rho).
On J_2 its total integrated intensity is one and its mark law is the
equal mixture on B(2e,rho), B(-2e,rho). Elsewhere Q is zero.

Fix a small cutoff 0<epsilon<1/4, below all these mark balls. Change
only the compensator on {|w|>epsilon} from the actual
k_s(w)|w|^(-d-sigma)dw ds to Q(s,w)dw ds. The multiplier ratio is
bounded and nonnegative, with zero allowed off the chosen windows.
The finite original jump rate is bounded by

    R_epsilon<=C B epsilon^(-sigma).                (CEG2.3)

The likelihood is the finite-point-process stochastic exponential
with that ratio. Exactly as in SA1, bounded-rate exponential moments
of the original large-jump count make its localized exponentials
uniformly integrable. It is a true mean-one martingale, conditionally
on F_0, and defines an auxiliary law P_tilt absolutely continuous with
respect to the original law. Its initial conditional law is unchanged.

No equivalence is needed. A jump where the new intensity is zero simply
sets the likelihood to zero; those paths have zero auxiliary mass.

### CEG2b. Exact path decomposition and the favorable event

The original evenness gives the pathwise decomposition

    V_s=M_s^epsilon+
             sum_{u<=s, |Delta V_u|>epsilon}Delta V_u,       (CEG2.4)

where M^epsilon is the compensated small-jump martingale. The annular
compensation between epsilon and the standard truncation radius is
zero by evenness; no full-tail first moment is used.

The large-jump likelihood has no common jumps or continuous covariation
with the small compensated tests. Thus M^epsilon remains a martingale
under P_tilt, with the unchanged small-jump compensator and

    E_tilt sup_{s<=1}|M_s^epsilon|^2
         <=C B epsilon^(2-sigma).                   (CEG2.5)

The new intensity Q is even as well. Therefore its standard-truncation
drift correction is zero. Even without this extra symmetry, (CEG2.4)
would retain the correct uncompensated-large-sum interpretation explained
in SA2; no omitted drift is inserted into the skeleton.

Under P_tilt the large-jump random measure has deterministic compensator
Q(s,w)dw ds. Its counting generating functions give the corresponding
Poisson law. In particular, the event A_{B_0} consisting of exactly one
jump in each window, with signs (-B_0,2B_0), and no other large jumps has

    P_tilt(A_{B_0}|F_0)=e^(-2)/4=:p_0.              (CEG2.6)

This equality is unchanged by an F_0-measurable sign choice. It does
not assert independence between A_{B_0} and the small-jump martingale.

Choose epsilon, after r and the windows, so that (CEG2.5) and the
maximal inequality give

    P_tilt(sup|M^epsilon|>=r/3 |F_0)<=p_0/2.

This is possible since sigma<2. On the intersection of the complement
of this event with A_{B_0}, the terminal velocity and the integral
position errors are each below 2r/3, after an inessential tightening
of the earlier skeleton margin. Hence the desired open box is reached
with auxiliary conditional probability at least p_0/2.

### CEG2c. Transfer to the original law

On A_{B_0}, exactly two large-jump factors occur in the likelihood.
The ratio Q/[k|w|^(-d-sigma)] on the steering balls is bounded by
C_r<infinity, uniformly over the old history and coefficient. Therefore

    Z_1<=exp(R_epsilon)max(1,C_r)^2=:L_r<infinity
                                                  on A_{B_0}. (CEG2.7)

For the successful event E contained in A_{B_0},

    p_0/2<=E[Z_1 1_E|F_0]<=L_r P(E|F_0).

Thus p_r=p_0/(2L_r)>0 proves (CEG2.1). These constants can be very
small. Their size is irrelevant to the critical endpoint argument;
their strict positivity and independence of the time-window scale
are essential.

This argument avoids subtracting a polynomial small-noise error from
an exponentially small ORIGINAL no-large-jump probability. The
auxiliary two-jump probability (CEG2.6) is fixed before epsilon shrinks.

## CEG3. Kinetic normalization leaves the critical Holder constant fixed

First suppose g(t,.) is globally gamma-Holder, with finite constant H,
at the deterministic terminal time t. Fix 0<h<t, put s=t-h, and condition
on F_s. Let

    x_c=X_s+h V_s,

and normalize the remaining trajectory by

    Xhat_u=[X_(s+hu)-X_s-hu V_s]/h^(1+1/sigma),
    Vhat_u=[V_(s+hu)-V_s]/h^(1/sigma),     0<=u<=1.   (CEG3.1)

The normalized law has exactly the same predictable even stable bounds:
the factors in the compensator cancel under w=h^(1/sigma)what.
The normalized starting phase is zero. The transport remains
dXhat/du=Vhat.

Write

    A_h=[g(t,x_c)-e dot V_s]/h^(1/sigma).

It is F_s-measurable. Choose B_0=e when A_h<=0 and B_0=-e when A_h>0.
Then

    |e dot B_0-A_h|>=1.                             (CEG3.2)

Choose a fixed radius r=r(H)>0, smaller than 1/20, so that

    r+H r^gamma<1/2.                                (CEG3.3)

On the terminal box in (CEG2.1),

    |e dot Vhat_1-e dot B_0|<r,

and the critical exponent gives exactly

    |g(t,x_c+h^(1+1/sigma)Xhat_1)-g(t,x_c)|
                                /h^(1/sigma)
         <=H |Xhat_1|^gamma<=H r^gamma.              (CEG3.4)

The equality of powers uses (1+1/sigma)gamma=1/sigma.
Equations (CEG3.2)--(CEG3.4) show that this entire open box is outside
the normalized graph, with scalar separation at least 1/2. Consequently

    P(e dot V_t=g(t,X_t) | F_(t-h))<=1-p_{r(H)}      (CEG3.5)

for EVERY h in (0,t). The positive constant is independent of h, the
conditioned phase, the graph's vertical offset and the original row.

## CEG4. Martingale convergence upgrades a fixed escape chance to zero mass

Let E={e dot V_t=g(t,X_t)}. The actual compensator is absolutely
continuous in time, so V has no jump at the fixed deterministic time t:
V_t=V_(t-) almost surely. Thus X_t,V_t, and the Borel event E are
measurable with respect to F_(t-), up to completion.

Choose a deterministic sequence h_n down to zero. Its sigma fields
F_(t-h_n) increase to F_(t-). Conditional expectation convergence gives

    E[1_E|F_(t-h_n)] -> 1_E almost surely.

The uniform upper bound 1-p_{r(H)} in (CEG3.5) makes this impossible
on E. Therefore P(E)=0.

This is the essential endpoint step. A uniform escape probability
alone would give only P(E)<=1-p; its validity after EVERY arbitrarily
late conditioning time, combined with terminal measurability, gives
zero mass. No quantitative martingale convergence rate is asserted.

## CEG5. Local graphs, occupation, and the remaining target premise

For a locally gamma-Holder g(t,.) and fixed t, restrict it to B_R and
extend it to a globally gamma-Holder scalar function by the McShane
formula for the metric |x-y|^gamma. Its finite constant is the local
constant on that ball. The extension agrees with g on B_R, so CEG4 gives

    P(E and |X_t|<=R)=0.

Let the integer R increase. This proves (CEG1.1). No temporal regularity
of the extensions is needed for this fixed-time argument. The original
event indicator is Borel in (t,omega), so Tonelli gives (CEG1.2).

Countable unions of such graph sets are also null. In d=1 this excludes
a monokinetic singular occupation component if its velocity graph has a
countable cover by Borel graphs with the stated local spatial exponent.
No such cover has been obtained for the arbitrary Borel graph supplied
by PSH. Ordinary Lusin continuity is not a quantitative critical Holder
bound.

For a subcritical exponent p<gamma, (CEG3.4) would instead carry the
factor h^(((1+sigma)p-1)/sigma), which diverges as h decreases. The box
radius and its escape probability then need not remain fixed. This
proof therefore does not exclude arbitrary continuous or merely
measurable velocity graphs, and it does not prove the target Holder
estimate for the original solution.

The new supported conclusion is exactly the endpoint zero-mass theorem
(CEG1.1)--(CEG1.2) for the full actual class (CEG0.1).

