# Uniform geometric coupling of one-sided logarithmic overshoots

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete finite-cutoff Borel-chain theorem; independent audit
requested. Abbreviation: LOG.

This note supplies the renewal estimate needed for the stationary
radial subclass. It uses only finite-rate chains. In particular it
does not assume existence or uniqueness of an infinite-activity law
for a measurable state-dependent coefficient. All estimates below
are uniform as the small-mark cutoff decreases to zero.

The theorem concerns one-dimensional decreasing paths in logarithmic
radius. Its minorization uses a single positive jump and has no
kinetic endpoint/density interpretation.

## LOG1. Abstract hypotheses and conclusion

Fix 0<alpha<1, sigma>0, and positive constants C_dom,c_tail. Assume
the Borel jump density n(z,tau), z in R, tau>0, satisfies

    0<=n(z,tau)<=bar_n(tau),
    bar_n(tau)=C_dom[tau^(-1-alpha)1_(0,1](tau)
                                      +e^(-sigma tau)1_(1,infinity)(tau)],
    n(z,tau)>=c_tail e^(-sigma tau)        for tau>=1.  (LOG1)

The constants are compatible, as is automatic whenever a density
satisfying LOG1 exists. No regularity in z is assumed. For any fixed
cutoff 0<epsilon<=1/4, let the chain X decrease by jumps tau with
rate density

    n_epsilon(z,tau)=n(z,tau)1_(tau>=epsilon).

Choose a fixed layer width L by the explicit conditions in LOG5.
For levels b_j=b_0+jL, record the overshoot E_j>=0 below b_j.
On passage to level b_(j-1), evolve the chain only if it has not
already passed that level. This gives Borel transition kernels
P_(j,epsilon) on [0,infinity), specified in LOG5.

There are constants eta>0, a in (0,1), kappa>1, C<infinity depending
only on alpha,sigma,C_dom,c_tail such that, for any two initial
overshoots e_1,e_2 at the same layer and any m>=0, the two layer
chains can be coupled with permanent coalescence time N_c satisfying

    E[kappa^(N_c)]<=C[e^(eta e_1)+e^(eta e_2)]^a,
    P(N_c>m)<=C[e^(eta e_1)+e^(eta e_2)]^a kappa^(-m). (LOG2)

The estimate is uniform in epsilon, in the layer origin b_0, and
in the Borel coefficient n. It also remains valid for arbitrary
inhomogeneous layer kernels obeying the bounds proved below, even
if they are not produced by one common spatial coefficient.

In particular the total variation distance of the two overshoot
laws after m layers is bounded by the right side of LOG2. Total
variation here means sup_A|mu(A)-nu(A)|; the coupling bound has no
extra factor two with this convention.

## LOG2. Literal finite-rate construction and the stopping times

The total proposal mass

    R_epsilon=integral_epsilon^infinity bar_n(tau)d tau

is finite. Take an ordinary Poisson clock of that rate, independent
marks with density bar_n/R_epsilon, and independent uniform [0,1]
variables. At a proposed mark tau from current state z, accept it
if U<=n(z,tau)/bar_n(tau), and otherwise leave the state unchanged.
At acceptance put z<-z-tau. This recursive construction makes a
unique path from each initial state for every realization of the
proposal data. It has finitely many proposals on every finite
auxiliary-time interval, hence cannot explode. Measurability follows
from the Borel acceptance function. Independence of future proposal
increments gives the usual strong Markov restart property directly.

For x>b, let T_b be the first auxiliary time with X<=b, and set
D=b-X_(T_b)>=0. If x<=b, T_b=0. The auxiliary clock is unrelated
to physical kinetic time.

Let

    ell_0=c_tail e^(-2sigma)>0.

The actual kernel contains the state-independent rate density
ell_0 1_[1,2](tau). It may be split as an independent baseline
Poisson mechanism plus the nonnegative remainder of the kernel.
Each such baseline jump decreases X by at least one. Consequently,
when 0<x-b<=L,

    E_x T_b <= (ceil(L)+1)/ell_0 <=(L+2)/ell_0.         (LOG3)

This bound also proves T_b<infinity almost surely. The independent
splitting is just another uniformization of the same finite-rate
Borel transition rule; it invokes no infinite-activity construction.

## LOG3. Uniform exponential moments of the overshoot

For u>=1, an overshoot D>u requires a jump larger than u at or before
T_b. The expected number of such jumps is at most

    E_x integral_0^(T_b) integral_u^infinity n(X_(s-),tau)d tau ds
       <=[C_dom/sigma]e^(-sigma u)E_x T_b.

The compensation identity here follows directly from the dominating
finite Poisson proposals. First stop also at a deterministic time,
then let that time increase; all counts and integrals are nonnegative.
Combining with LOG3 gives

    P_x(D>u)<=[C_dom(L+2)/(sigma ell_0)]e^(-sigma u),
                                                        u>=1. (LOG4)

Choose eta=sigma/2. The identity
`E e^(eta D)=1+eta integral_0^infinity e^(eta u)P(D>u)du`
and the trivial probability bound on [0,1] imply

    E_x e^(eta D)<=b_L,
    b_L=e^eta+[eta C_dom(L+2)/(sigma ell_0(sigma-eta))]
                                             e^(-(sigma-eta)). (LOG5)

This is uniform in the initial distance in (0,L], the cutoff,
the level, and the measurable coefficient. It grows only linearly
in L. The strict positivity of all jumps is used in LOG3; no
cancellation or centering of the auxiliary process is present.

## LOG4. A common overshoot minorization by one baseline jump

For a fixed L>=4, suppose the starting distance lies in [1,L].
Define

    m_small=integral_0^(1/4) tau bar_n(tau)d tau
            =C_dom(1/4)^(1-alpha)/(1-alpha),
    t_* = min(1,1/(8m_small)),
    R_large=integral_(1/4)^infinity bar_n(tau)d tau,
    d_L=c_tail e^(-sigma(L+3)),
    ell_L=d_L(L+2).                                    (LOG6)

The actual kernel contains the state-independent uniform density
d_L on J=[1,L+3]. Split this baseline into its own Poisson process.
Dominate the remainder by bar_n-d_L 1_J, which is nonnegative.
The remainder proposals with marks >=1/4 have rate at most R_large.
The proposed total size of all smaller marks by time t_* has mean
at most t_*m_small, uniformly in the cutoff epsilon<=1/4. Markov's
inequality therefore gives probability at least one-half that this
total size is <=1/4.

Consider the event that no remainder large mark is proposed by t_*
and that the proposed total small size by t_* is <=1/4. Its probability
is at least (1/2)exp(-R_large t_*). The large and small proposal
processes and the separate baseline process are independent. Before
the first baseline jump, the actual accepted decrease on this event
is at most 1/4. Hence the process has not yet crossed b, and its
distance above b lies in [3/4,L].

For any pre-jump distance h in this interval and any y in [1,2],
a baseline mark of size h+y lies in J and lands exactly at b-y.
The mark-to-overshoot map has Jacobian one. Conditional on the
pre-jump history, its density is the fixed d_L times the baseline
waiting-time factor. Integrating the first baseline time over
[0,t_*] gives, for every Borel A subset [1,2],

    P_x(D in A)>=epsilon_L |A|,
    epsilon_L=(1/2)d_L t_*
                         exp[-(R_large+ell_L)t_*]>0.    (LOG7)

This lower bound deliberately also suppresses some proposals after
the hitting time; that only reduces the event and causes no issue.
Using the full proposed small size rather than the accepted size
makes the good event independent of the first baseline mark. Thus
feedback of the Borel coefficient cannot bias the landing density
used in LOG7. The estimate is uniform for every starting distance
in [1,L] and every epsilon<=1/4.

Let nu_0 be uniform probability on [1,2]. Since |[1,2]|=1, LOG7
is the literal minorization `Law(D)>=epsilon_L nu_0`. If desired
replace epsilon_L by min(epsilon_L,1/2); below we make that harmless
replacement and denote the resulting number by e_0 in (0,1/2].

## LOG5. Overshoot chain and explicit Lyapunov constants

Choose L to be any integer >=4 satisfying

    e^(-eta L)<=1/4,
    b_L<=(1/8)e^(eta(L-1)).                             (LOG8)

Such an integer exists because b_L is affine in L. The least integer
satisfying these inequalities is one fully specified choice. All
constants from now on use this L, and e_0 is the LOG7 minorization
constant for this same L.

The transition from overshoot E=e below b_j to the next layer is:

    if e>=L:  E'=e-L;
    if e<L:   start X at b_j-e, stop on X<=b_(j-1),
              and set E'=b_(j-1)-X.                    (LOG9)

The first branch is deterministic because the next level has already
been passed. The second starts at distance L-e in (0,L] above the
next level. It therefore has the exponential moment bound LOG5.
For e in the small set C=[0,L-1], its distance is in [1,L], so

    P_j(e,.)>=e_0 nu_0(.)                   for e in C. (LOG10)

Put V(e)=e^(eta e). LOG5, LOG8, and the deterministic branch give

    P_j V(e)<=b_L                           for e in C,
    P_j V(e)<=V(e)/4                        for e outside C. (LOG11)

For the short interval L-1<e<L, use
b_L<=e^(eta(L-1))/8<=V(e)/8. For e>=L, use
V(e-L)=e^(-eta L)V(e)<=V(e)/4. These arguments establish LOG11
uniformly for every layer, not merely for a stationary chain.

## LOG6. Explicit coupling and exponential return times

Use two copies at the same layer. Before they coalesce, outside
C x C use any coupling of their one-step laws, for example independent
draws. Let S(e_1,e_2)=V(e_1)+V(e_2)>=2. From LOG11 and LOG8,

    E[S_next | e_1,e_2]<=S(e_1,e_2)/2
                                      outside C x C.  (LOG12)

Indeed if both coordinates are outside C, the factor is at most
1/4. If only one is outside, its V is at least e^(eta(L-1))>=8b_L.
The other coordinate contributes at most b_L, so the total is at most
(1/4+1/8) times the outside coordinate's V, and hence at most S/2.

Let T_C be the first layer time when both coordinates belong to C.
The process `2^(m wedge T_C)S_(m wedge T_C)` is a nonnegative
supermartingale. Since S>=2, first stopping at a bounded m and then
using Fatou and the tail estimate gives

    P(T_C>m)<=S_initial/2^(m+1),
    E[2^(T_C)]<=S_initial/2.                            (LOG13)

In particular return is almost sure. This proof works unchanged for
nonhomogeneous layers.

Whenever both coordinates lie in C, split both transition laws using
their common component e_0 nu_0. With probability e_0, draw one common
value from nu_0, and make both coordinates equal to it. With the
remaining probability, draw from the two residual probability laws
(they may be coupled independently). The residual laws are Borel
because the original transition kernels are Borel. Once equal, use
the same future transition draws; equality is then permanent.

Conditional on failure of an attempted coupling, the next pair has

    E S_next <= 2b_L/(1-e_0).                           (LOG14)

By LOG13, the number D of steps from one failed attempt to the next
attempt, including the failed step, satisfies

    E[2^D | history, failure] <= M_L,
    M_L=2b_L/(1-e_0)>=2.                               (LOG15)

This follows since `E[2^(1+T_C) | next pair]<=S_next` and then
LOG14 applies. No independence of successive return times is needed.

Choose

    a=min(1/2, log(1/(1-e_0))/(2 log M_L)),
    kappa=2^a>1,
    Q=(1-e_0)M_L^a<1.                                 (LOG16)

Conditional Jensen/Hölder applied to LOG15 gives E[kappa^D]<=M_L^a.
The first return from an arbitrary initial pair has
`E[kappa^(T_C)]<=(S_initial/2)^a` by LOG13. Each coupling attempt
uses an independent Bernoulli coin with success probability e_0.
Conditioning successively on the history bounds the weighted cost of
j failed cycles by Q^j, even though their lengths are dependent and
the layer kernels vary. The successful attempt takes one final step.
Summing the geometric series yields the explicit estimate

    E[kappa^(N_c)]
        <=(S_initial/2)^a [e_0 kappa/(1-Q)].             (LOG17)

There are almost surely infinitely many available returns unless
coupling has already succeeded; LOG13 supplies each return and the
Bernoulli coins then give eventual success. Alternatively LOG17 is
obtained first with a bounded number of attempts and then by monotone
convergence. Markov's inequality gives LOG2 with
`C=2^(-a)e_0 kappa/(1-Q)` enlarged if needed to cover an initially
equal pair. This completes the proof.

## LOG7. What has and has not been proved

This is an actual total-variation contraction for one-dimensional
logarithmic overshoots. It is uniform in the small-jump truncation
and uses measurable coefficients. Every process constructed above
has finite proposal rate; no assertion about convergence of those
processes is needed or made.

For application to one fixed smooth function on one fixed finite
logarithmic domain, the omitted small generator part can be bounded
by its individual derivative times C epsilon^(1-alpha). Dynkin's
identity for the finite chain is then sufficient, and epsilon can
decrease only after the fixed-domain estimate is written. This is
the intended route to a radial estimate without a rough-law premise.

The present note by itself does not prove local Hölder continuity
in the logarithmic variable, nor the full kinetic target. It proves
geometric forgetting across successive fixed-width log layers. The
radial forcing and macroscopic velocity-tail reduction must still
be supplied in an application note. It would be incorrect to call
LOG a minorization of kinetic endpoints or to transplant its
one-sided order argument to the full kinetic state process.
