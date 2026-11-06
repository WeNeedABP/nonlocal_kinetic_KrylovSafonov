# Averaging a full initial velocity fibre: terminal obstruction and restricted overlap

Date: 2026-10-27. Author: `/root/near_local_audit`.
Status: written auxiliary extension, with separate audit requested.
The exact kinetic Holder target remains unresolved.

This note asks what is gained by averaging the starting velocity while
keeping the starting position deterministic. It proves two complementary
facts. A uniform terminal minorization by Lebesgue measure still fails,
even with a fixed full-dimensional bounded initial velocity density.
Nevertheless, within the complete single-focus coefficient class,
terminal spatial laws from nearby starting positions have a quantitative
overlap independent of forward concentration. Thus a fixed reference
minorization and mutual overlap must not be conflated.

## AVF1. Saved input used, with its exact quantifiers

The only non-elementary input to the obstruction below is FT1 in
`finite_time_nonconcentration.md`, blob
`1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d` (its proof was unchanged
after the independent audit recorded in `finite_time_audit.md`).
Its proof and the underlying spacetime two-scale argument N8a in
`source_checks.md` were inspected for this application.

For every order sigma in (0,2), every strict scalar bounds
0<lambda_bar<Lambda_bar, and every fixed nonempty compact time interval
I contained in (0,infinity), FT1 gives one-dimensional periodic
finite-shell coefficients b_N(y,u), even in u and between those bounds,
and circle sets E_N such that, for the corresponding circle process
Z started from the same Haar probability H,

    H(E_N) -> 0,
    |I|^(-1) integral_I P(Z_q in E_N) dq -> 1.

The circle has period 2pi. Each b_N equals a fixed constant baseline
outside finitely many jump annuli, all bounded away from u=0 for fixed N.
The construction uses an additive constant-kernel small-jump process
and accepted finite-rate large-jump proposals. No stationary initial
law is substituted for H.
Selecting one q_N in I therefore gives P(Z_(q_N) in E_N)->1.

The saved N10 construction in `source_checks.md` uses this fact with
both X_0 and V_0 distributed. The following modification keeps X_0 fixed.

## AVF2. Actual terminal concentration from a deterministic position

Fix any d>=1, 0<sigma<2 and 0<lambda<Lambda. Choose strict interior
bounds lambda<lambda_bar<Lambda_bar<Lambda, and then delta in (0,1/2)
so small that

    (1-delta)lambda_bar >= lambda,
    (1+delta)Lambda_bar <= Lambda.

Fix T>0 and P>0. Put

    c_(d,sigma)
      = integral_(R^(d-1)) (1+|z|^2)^(-(d+sigma)/2) dz,
    a = 2pi/P,
    q_0 = c_(d,sigma) a^sigma T^(1+sigma)/(1+sigma),

with c_(1,sigma)=1. Apply AVF1 on
I=[(1-delta)q_0,(1+delta)q_0], choose q_N as there, and set
c_N=q_N/q_0. For 0<=t<T define the d-dimensional coefficient

    k_N(t,x,v,w)
      = c_N b_N(a[x_1+(T-t)v_1], a(T-t)w_1).          (AVF2.1)

For t>=T extend it by any fixed admissible constant. The physical
kernel is k_N(t,x,v,w)|w|^(-d-sigma). It is measurable, increment-even,
and lies between the fixed original bounds lambda and Lambda.
Its base dependence is Markovian: no extra hidden initial label is used.

For fixed N, every nonconstant perturbation requires
|w_1|>=r_N>0 uniformly for t in [0,T], hence also |w|>=r_N.
Its total proposal intensity is finite. Thus the constant stable kernel
restricted to |w|<r_N, plus one finite dominating marked Poisson process
on |w|>=r_N, constructs the actual kinetic process pathwise.
State-dependent acceptance preserves
the exact displayed kernel. This justifies the following coordinate
calculation for each member of the sequence, without a rough-process
existence limit.

Set X_0=0. Choose V_(0,1) uniformly on any interval of length P/T,
and choose its other coordinates independently with any one fixed
bounded compactly supported probability density. This is one fixed
full-dimensional bounded compactly supported velocity density for all N.
Define

    Y_t = X_(t,1)+(T-t)V_(t,1).

The kinetic drift cancels exactly, and a velocity jump w changes Y
by (T-t)w_1. Integrating out w_2,...,w_d gives the one-dimensional jump
density c_(d,sigma)|w_1|^(-1-sigma), multiplied by the displayed b_N.
After changing variable u=a(T-t)w_1, the circle coordinate aY_t has
generator c_N c_(d,sigma) a^sigma (T-t)^sigma L_(b_N). Symmetric
compensation introduces no drift because the projected kernel is even.
Its law is therefore the circle law in AVF1 at time

    q(t) = c_N c_(d,sigma) a^sigma
           [T^(1+sigma)-(T-t)^(1+sigma)]/(1+sigma).
                                                               (AVF2.2)

The initial phase aY_0=aT V_(0,1) is Haar modulo 2pi, exactly because
the initial interval length is P/T. No independence between this phase
and a remaining initial velocity variable is needed. Since Y_T=X_(T,1)
and q(T)=q_N,

    P(a X_(T,1) mod 2pi in E_N) -> 1.               (AVF2.3)

For d=1, one may take T=P and average V_0 uniformly over [2,3].
A uniform mixture over [2,3] and [-3,-2] also starts the phase from H.
Thus even the full symmetric velocity annulus used by the sharp-fibre
arguments does not prevent the terminal phenomenon in dimension one.

The upper stable bound and evenness give a uniform maximal p-moment for
V and X for any p in (0,min(1,sigma)), by the small-jump L2 martingale
bound and the integrable p-moment of large jumps. Hence for every
epsilon>0 there is one R such that P(|X_T|>R)<=epsilon uniformly in N.
Intersecting the periodic receiving slabs in (AVF2.3) with [-R,R]^d
gives sets A_N of volume tending to zero and mass at least 1-epsilon-o(1).

In particular no coefficient-uniform terminal spatial minorization

    Law(X_T)(dx) >= c 1_B(x) dx,

can hold with c>0 on any one fixed positive-volume bounded B. Otherwise
its mass outside the periodic receiving slabs would be at least
c(|B|-o(1)), contradicting (AVF2.3). The same argument excludes a
fixed-terminal phase-space Lebesgue minorization and fixed-terminal
spatial uniform integrability. It does not exclude a reference measure
depending on the coefficient, mutual overlap of two laws, or occupation
integrated over a time interval.

## AVF3. Mutual terminal spatial overlap for the single-focus class

Now fix one kernel of the form

    k(t,x,v,w)=b(t,x+(T-t)v,w),                     (AVF3.1)

in arbitrary dimension. Assume its actual process is constructed by
one state-independent additive small-jump process plus finitely many
state-independent Poisson proposals, accepted as a measurable function
of t, the displayed focal coordinate, the mark, and the external
acceptance variable. All finite-shell focused examples above satisfy
this after interpreting b as a function of the first focal coordinate.
No uniform finite-proposal rate is assumed across a family.

Take a fixed probability density rho for the starting velocity,
independent of the external noises, and deterministic starting position x.
Let J_t=V_t-V_0. The focal coordinate obeys

    Y_t=X_t+(T-t)V_t=Y_0+integral_0^t (T-r)dJ_r,
    Y_0=x+T V_0.

By interlacing the finite proposals, the pair (Y,J) is a measurable
functional of Y_0 and external noise alone. Therefore Y is a Markov
process in its own coordinate, with one common terminal transition
kernel P_(0,T) independent of x and of the decomposition Y_0=x+TV_0.
Because X_T=Y_T, its terminal spatial law is

    mu_x = q_x P_(0,T),
    q_x(y)=T^(-d)rho((y-x)/T).                     (AVF3.2)

Define probability total variation by
TV(mu,nu)=sup_A |mu(A)-nu(A)|, so common overlap mass is 1-TV.
Markov contraction gives the exact bound

    TV(mu_x,mu_x')
      <= (1/2) integral |rho(v)-rho(v+(x-x')/T)| dv. (AVF3.3)

For rho uniform on a rectangular box with side lengths L_i,

    overlap(mu_x,mu_x')
      >= product_i (1-|x_i-x_i'|/(T L_i))_+.        (AVF3.4)

For rho in W^(1,1), the corresponding bound is
TV(mu_x,mu_x') <= |x-x'| ||grad rho||_1/(2T).
These constants contain no shell count, proposal rate, density bound,
coefficient derivative, or receiving-variable entropy.

One can also see (AVF3.4) by coupling initial velocities so that
x+TV_0=x'+TV_0' on their maximal common translated-box part. Use the
same external noises there. The focal coordinates and all accepted
jumps agree, and hence X_T=X_T'. The terminal velocities need not agree;
this is a spatial overlap statement only.

AVF2 and AVF3 are compatible: the common terminal spatial distribution
may be very concentrated, while its dependence on the averaged starting
position is uniformly regular. The proper quantity for the research
target is potentially an overlap between actual laws, not a Lebesgue
lower floor at a fixed terminal time.

## AVF4. Remaining obligation after this probe

The representation (AVF3.2) fails for a general coefficient
k(t,x,v,w): the focal-coordinate dynamics retain the extra state
variable V, and the accepted-jump path can depend on how Y_0 was split
into x and TV_0. Neither initial velocity averaging nor evenness removes
that dependence. A successful extension would need either a quantitative
comparison of those conditional dynamics or a time-integrated spatial
overlap/occupation estimate. AVF2 rules out replacing that step by a
fixed universal terminal Lebesgue minorization.

The next concrete question is whether time randomization supplies a
coefficient-uniform overlap for two fibre-averaged laws despite these
hidden-state differences. No such estimate is established here.
