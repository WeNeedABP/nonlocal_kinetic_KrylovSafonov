# Nonlocal Doblin--Fourier contraction from actual finite reset channels

Date: 2026-10-28. Author: `/root/coupling`, with the common-reset idea
independently obtained by `/root`.
Status: complete auxiliary theorem for consistent Markov velocity laws
whose coefficients are independent of position; independent audit requested.
The passage to the original classical proper-class Holder theorem is a
separate root-owned argument. No assertion for general x-dependent kernels.

## NDF1. Exact law class and conclusion

Write sigma=2s in (0,2). Let V be a conservative, time-inhomogeneous
strong Markov family in R^d with cadlag paths, no continuous martingale
part, zero symmetric-truncation drift, and jump compensator

    k(t,V_(t-),w) dw dt,
    k(t,v,w)=k(t,v,-w),
    lambda |w|^(-d-sigma) <= k(t,v,w)
                         <= Lambda |w|^(-d-sigma).          (NDF1.1)

The same transition family must govern continuation from every starting
time and velocity. In particular these hypotheses hold for the repository's
finite interlacing realization, with an additive symmetric stable baseline
below a cutoff and finitely many state-dependent proposals above it, when
the original coefficient depends on (t,v,w) alone. Everything below is
uniform in that cutoff. It does not assert uniqueness or a Markov property
for arbitrary weak limits or arbitrarily selected martingale solutions.

Set X_t-X_s=integral_s^t V_r dr. Define the complex terminal-velocity measure

    Q^xi_(s,t)(v,A)
       = E_(s,v)[ exp(-i xi dot integral_s^t V_r dr) 1_(V_t in A)].

There are c,C>0 depending only on d,sigma,Lambda/lambda such that

    ||Q^xi_(s,t)(v,.)||_TV
       <= C exp[-c lambda^(1/(1+sigma))
                       (t-s)|xi|^(sigma/(1+sigma))].       (NDF1.2)

The proof uses actual marked jumps and a common terminal measure. It
requires neither a velocity endpoint density nor a Harnack theorem.

## NDF2. Conditional small-time velocity control

For every stopping time tau, a>0 and h>0, the actual upper bound and
evenness give

    P(sup_(0<=r<=h)|V_(tau+r)-V_tau|>a | F_tau)
                       <= C_0 Lambda h a^(-sigma),         (NDF2.1)

with the right side harmlessly capped at one. Split at jump size a/4:
the expected number of larger jumps is at most C Lambda h a^(-sigma),
while the smaller compensated martingale has conditional second moment
at most C Lambda h a^(2-sigma). Doob's inequality pays its maximum.
Every finite symmetric annulus has zero compensating drift. This argument
works for sigma<=1 as well and requires no global velocity moment.

Additional independent marks used to thin a finite channel preserve the
bound. We use (NDF2.1) under the original law, not under a law conditioned
to have no selected jumps.

## NDF3. A common killed velocity measure

Fix a center z and radius r. Put D=B_(3r)(z), U=B_(r/4)(z), and

    a_r=lambda (9r/4)^(-d-sigma),
    q(y,du)=a_r 1_U(u)du, for y in B_(2r)(z),
    q(y,du)=0 otherwise.

For y in B_(2r), every u in U has |u-y|<=9r/4, so q(y,du) is a
subchannel of the actual jump kernel k(t,y,u-y)du. There is no need to
exclude u=y: the lower stable density grows there, while q itself is
bounded, integrable, and has finite first moment. Mark actual jumps with
acceptance probability q/k using independent uniforms. Its total rate
is at most Q_r=a_r|U|=c_1 lambda r^(-sigma).

Choose kappa>0 depending only on d,sigma,Lambda,lambda so small that

    h=kappa r^sigma,
    C_2 Lambda h r^(-sigma)+Q_r h <=1/2,           (NDF3.1)

and all later survival bounds below are at least one half. Let P^D be
the original velocity transition killed at the first exit from D.
For a starting y in B_r(z), and any tau between s and s+h, the event
H_tau that V has stayed in B_(2r)(z) and no selected jump has yet occurred
has probability at least one half. This follows by the union bound from
(NDF2.1) and E N_selected <= Q_r h. In particular it uses no drift claim
for the channel-removed process.

Compensate the FIRST selected jump on H_tau, then use the common strong
Markov continuation from its receiver u. For every nonnegative terminal
test f,

    P^D_(s,s+h)f(y)
       >= a_r integral_s^(s+h) P_(s,y)(H_tau)
                         integral_U P^D_(tau,s+h)f(u)du dtau
       >= (a_r/2) integral_s^(s+h) integral_U
                                      P^D_(tau,s+h)f(u)du dtau.

Thus all y in B_r(z) have the COMMON lower measure

    Theta_(s,r,z)(A)
       =(a_r/2) integral_s^(s+h) integral_U
                                      P^D_(tau,s+h)(u,A)du dtau. (NDF3.2)

Starting in U leaves a fixed distance from the boundary of D. Applying
(NDF2.1) again and decreasing kappa if needed gives

    Theta_(s,r,z)(R^d) >= a_r h|U|/4 =: theta_0>0.         (NDF3.3)

Here theta_0 is structural and independent of r,s,z and the cutoff.
The law after the selected jump may be singular: it is deliberately
retained as P^D in the common measure. Receiver resetting and common
continuation are legitimate because k is independent of X. If k depends
on X, equal velocity receivers with different positions do not share
this continuation, which is exactly where this argument stops.

## NDF4. Positive probability of a fixed narrow velocity tube

Let gamma:[s,s+L0]->R^d be Lipschitz with Lipschitz constant at most H.
Fix eta>0. There is a positive structural number m0=m0(eta,H,L0) such
that, starting at gamma(s),

    P(sup_t |V_t-gamma(t)|<eta)>=m0.                       (NDF4.1)

Here is a finite construction paying this familiar support statement.
Divide into N equal blocks of length h=L0/N, with N sufficiently large
that Hh<=eta/8 and C Lambda h eta^(-sigma)<=1/8 for the fixed constants
needed in (NDF2.1). At the start of a block suppose
|V-gamma(start)|<eta/4. Before the first selected jump, require velocity
increments smaller than eta/8. Use the finite reset channel with receiver
ball B_(eta/8)(gamma(end)), enabled while V is in
B_(eta/2)(gamma(start)). Every receiver increment has size less than eta,
so a constant density lambda eta^(-d-sigma) on that ball is dominated by
the actual jump density. Its rate is Q=c lambda eta^(-sigma).

As in NDF3, for every tau in the FIRST HALF of the block, the original-law
probability of staying within eta/8 of the starting velocity and having
no selected jump before tau is at least one half, after enlarging N.
After the selected jump, the conditional probability that the velocity
changes by less than eta/8 through the remainder of the block is at
least one half, by (NDF2.1). First-jump compensation therefore gives
probability at least Qh/8 for this entire block event. The pre-jump path,
the receiver, and the post-jump path stay within eta of gamma, and the
terminal velocity lies in B_(eta/4)(gamma(end)). These assertions follow
from the displayed eta/8 margins and Hh<=eta/8.

Iteration over the N blocks gives m0=(Qh/8)^N>0. The finite construction
works also for sigma<1: choose h small enough for both the time-to-space
constraint Hh<=eta/8 and the stable fluctuation constraint. No moving-frame
drift domination or continuous-path support theorem is being assumed.

## NDF5. Opposite phases and terminal-velocity cancellation

First normalize lambda=1. Fix a unit vector e and initial velocity v.
Take L0=1+pi and the two velocity center paths

    gamma_1(s+t)=v,
    gamma_2(s+t)=v+min(t,1,L0-t)e,  0<=t<=L0.

Both begin and end at v, have Lipschitz constant one, and their
integrated e-components a_i differ by pi. Apply NDF4 with a small eta
to obtain path submeasures R_i of mass at least m0, satisfying

    |V_(s+L0)-v|<=eta,
    |e dot (X_(s+L0)-X_s)-a_i|<=eta L0.

Replace each R_i by m0 R_i/(2 mass(R_i)). They now have equal mass m0/2
and their sum is dominated by the full path law; the factor one half
pays possible overlap. Choose rho>eta, and continue both portions for
h=kappa rho^sigma while killing velocity on exit from B_(3rho)(v).
Let E_i be the resulting positive joint measures of displacement and
terminal velocity. Their sum is dominated by the full joint law M.

NDF3 gives a common lower measure for their velocity marginals:

    nu_i >= Theta := (m0/2)Theta_(s+L0,rho,v),
    Theta(R^d)>=(m0/2)theta_0=:theta_* >0.

Trim E_i by its terminal-velocity density dTheta/dnu_i, obtaining F_i.
Then F_i<=E_i, both velocity marginals equal Theta, and F_1+F_2<=M.
With Phi_i=a_i+h e dot v, their phases satisfy

    |e dot displacement-Phi_i|<=epsilon,
    epsilon=eta L0+3rho h,
    Phi_2-Phi_1=pi.                                    (NDF5.1)

Choose rho first so that 3kappa rho^(1+sigma)<1/8 and then eta<rho so
that eta L0<1/8. The Fourier transforms in displacement obey

    ||hat F_i-e^(-i Phi_i)Theta||_TV <=epsilon Theta(R^d).

The two central complex measures cancel exactly. The unretained positive
mass is 1-2Theta(R^d), hence with L=L0+h,

    sup_v,|e|=1 ||Q^e_(s,s+L)(v,.)||_TV
       <=1-2(1-epsilon)Theta(R^d)
       <=1-delta,  delta=2(1-epsilon)theta_* >0.           (NDF5.2)

All submeasures were obtained from the actual process. There is no
claim that the terminal velocities have densities, and no replacement
of a singular actual continuation by an additive reference process.

## NDF6. Scaling, composition, and spatial density consequence

For lambda=1, scale time by r^sigma, velocity by r, displacement by
r^(1+sigma), and subtract the starting ballistic velocity. The rescaled
kernel remains even with the same structural bounds. For xi!=0 take
r=|xi|^(-1/(1+sigma)); then the rescaled frequency is a unit vector.
NDF5 gives the contraction 1-delta over a time block
L|xi|^(-sigma/(1+sigma)).

Position independence and the common Markov transition family give the
complex composition identity

    Q^xi_(s,t)(v,A)=integral Q^xi_(r,t)(u,A) Q^xi_(s,r)(v,du).

Total variation is submultiplicative in this identity. Iterate complete
blocks and bound the remainder by one. This gives (NDF1.2) with lambda=1.
For general lambda, scale velocity and displacement by lambda^(1/sigma),
which normalizes the lower bound to one and the upper bound to
Lambda/lambda. The spatial frequency is multiplied by lambda^(1/sigma),
giving exactly the power lambda^(1/(1+sigma)) in (NDF1.2).

In particular the displacement characteristic function satisfies the same
bound. At every positive elapsed time its spatial distribution has a
C-infinity density. For each integer m>=0, Fourier inversion gives the
uniform derivative bound

    ||D^m_x p_(s,t)||_infinity
       <= C_m [lambda^(1/(1+sigma))(t-s)]^(-(d+m)(1+sigma)/sigma).

The same bound holds after arbitrary probability mixtures of initial
positions and velocities, provided the future uses the same Markov family:
the starting-position Fourier factor has modulus one. It is uniform in
finite-interlacing cutoffs, and the Fourier bounds pass to weak limits
of the spatial marginals. No Markov property of a limiting law is needed
for that last passage. Root owns the separate original-equation and
failure-law interface; it must not be inferred from this auxiliary note.

## NDF7. Source and scope

The opposite-phase/trimming architecture is inspired by Section 2 of
Loher--Mooney--Mouhot, *Doblin--Fourier cancellation and kinetic Aleksandrov
estimates*, arXiv:2610.03083v2, especially Sections 2.3--2.6, read directly
at https://arxiv.org/pdf/2610.03083 on 2026-10-28. That paper treats local
diffusion. The finite-jump common minorant NDF3 and tube construction
NDF4 above are proved here for the nonlocal class, rather than imported
from a local Harnack statement.

The required common velocity continuation and Fourier composition both
use position independence. Their failure for arbitrary measurable
x-dependence is not repaired by any claim in this note. The repository's
full exact target therefore remains unresolved by NDF alone.
