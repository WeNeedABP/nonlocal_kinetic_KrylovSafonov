# Actual coefficient forcing cannot write a full dense focal packet at fixed strength

Date: 2026-10-29. Author: `/root/receiver_trace`.
Status: new actual-law packet inequality, author reconstructed;
independent audit requested. It is not a nonlinear decoder theorem
or a resolution of the exact Holder target.

Exact source read in full:
PTC, `../2026-10-28-continuation/source_power_terminal_projection_concentration.md`,
`b2e48bd3e2adf15c23fc469d1f9b6860b004ccca`.
The standard original stable beta-moment estimate is the one in
OCM6/MRP3, already read for SCH. No phase density, independent-digit
prior, product Riesz ansatz, or Fourier representation of the kernel
is assumed here.

## PGB1. A uniform circle concentration estimate for actual velocities

Let (X,V) be an actual kinetic law in any dimension, with the full
predictable increment-even stable bounds lambda,Lambda at order
0<sigma<2. Fix a physical time buffer a>0. Assume, for one
0<beta0<min(1,sigma),

    sup_(t in [a,T]) E|V_t|^beta0<=M0<infinity.        (PGB1.1)

This holds for the original sharp/source families with their uniform
compact initial velocity laws. Let e be a deterministic unit vector.
PTC gives a structural 0<beta<1, after reducing its exponent if
necessary, such that uniformly in t in [a,T], e and c,

    P(|e.V_t-c|<=r)<=C_a r^beta,       0<r<=1.          (PGB1.2)

Let nu_t be the law of e.V_t modulo 2pi. For a circular interval of
radius r, split the original velocity at |V_t|<=R. There are at most
C(1+R) relevant translates of that interval; use PGB1.2 on each
and Markov's inequality on the discarded tail. Thus

    sup_y nu_t{dist_circle(z,y)<=r}
       <=C_a(1+R)r^beta+M0 R^(-beta0).

Choose R=r^(-beta/(1+beta0)). We obtain

    sup_y nu_t(B_circle(y,r))<=C r^theta,
    theta=beta beta0/(1+beta0)>0,       0<r<=1.         (PGB1.3)

The constant is uniform in the actual coefficient and the phase
correlations, but depends on the stated moment bound and buffer.
It is essential to pay the periodization tails: a real-line small-
ball estimate cannot simply be summed over infinitely many periods.

## PGB2. The packet Gram bound, with arbitrary correlations

For an integer K>=1, let

    psi_j=exp(i[A_t+j e.V_t]),       j=0,...,K-1,       (PGB2.1)

where A_t is ANY real random variable on the original probability
space. It can depend on the entire phase state or history. Since
the same phase A_t is present in every component,

    E[psi_j conjugate(psi_l)]=E exp(i(j-l)e.V_t).

The Gram matrix consequently depends only on nu_t. For every vector
c in C^K,

    E|sum_j c_j psi_j|^2
                        <=C K^(1-theta) sum_j |c_j|^2. (PGB2.2)

Here is a proof with no hidden orthogonality under the actual law.
Let F_K be the Fejer kernel on the circle, with Fourier coefficients
(1-|j|/K)_+. The kernel V_K=2F_(2K)-F_K has Fourier coefficient
one for |j|<=K and satisfies

    |V_K(y)|<=C K(1+K dist_circle(y,0))^(-2),
    int |V_K|<=C.

For P(y)=sum_(j=0)^(K-1)c_j exp(ijy), reproduction P=P*V_K and
Cauchy--Schwarz give |P(y)|^2<=C(|P|^2*|V_K|)(y), with the
fixed normalized Haar convention. Integrating against nu_t, the
dyadic circle annuli and PGB1.3 give

    sup_z int |V_K(y-z)|nu_t(dy)<=C K^(1-theta).

Haar Parseval then proves PGB2.2. This is a bound on the ACTUAL
Gram matrix, not replacement of that matrix by the identity.

By Hilbert-space duality, for every square-integrable complex random
variable C_t, including one correlated arbitrarily with psi,

    sum_(j=0)^(K-1) |E[C_t psi_j]|^2
                 <=C K^(1-theta) E|C_t|^2.             (PGB2.3)

No filtration assertion is needed for this last purely probabilistic
inequality. A future weighting may be used in it as a bounded random
variable; that does not assert any changed compensator under its tilt.

## PGB3. The inequality pays bounded original coefficient rows

Take an initially measurable tag J with |J|<=1. At a fixed mark w
write the ORIGINAL multiplier as k_t(w)=a0+b_t(w), where a0 is any
fixed scalar and |b_t(w)|<=epsilon. For example, a0=(lambda+Lambda)/2
and epsilon=(Lambda-lambda)/2 always provide such a split. The row
b_t(w) may depend on the full original past, phase and mark.

For any common carrier A_t, apply PGB2.3 with C_t=J b_t(w). This
gives the packetwise coefficient-forcing bound

    sum_j |E[J b_t(w) psi_j]|^2
                            <=C epsilon^2 K^(1-theta). (PGB3.1)

This requires NO Fourier total-variation bound on b. In particular
it applies to a bounded nonlinear selector such as the sign of a
large sum of correlated phase digits.

For the special phase packet

    psi_j(t)=exp(i[n.X_t+m_j(t).V_t]),
    m_j(t)=m0(t)+j e,

suppose |m_j(t)|<=M for all packet members, with M>=1. Define the
collision forcing of the perturbation by

    W_j(t)=int (1-cos(m_j(t).w))
                       E[J b_t(w) psi_j(t)] nu(dw).

Minkowski's inequality, PGB3.1 and the deterministic diagonal bound
1-cos(m_j.w)<=C min(M^2|w|^2,1) imply

    (sum_j |W_j(t)|^2)^(1/2)
                <=C epsilon M^sigma K^((1-theta)/2).   (PGB3.2)

The full stable mark integral is finite and is exactly of order
M^sigma. The same assertion for the FULL collision generator uses
C_t=J k_t(w) and replaces epsilon by Lambda. No coefficient was
frozen, averaged over a different law, or differentiated.

PGB3.1--2 are coefficient-forcing estimates. They are not estimates
of the original color jump energy int |delta b_color|^2 K. That
energy cannot be substituted for epsilon^2 without another argument.

## PGB4. An exact rapid-refocusing sampling obstruction

Set p=1+sigma. Let L>=2, choose a scalar spatial frequency
n=L^p, let K=floor(L), and take focus times

    T_j=t0+j/n,       j=0,...,K-1.

Assume the entire interval

    [s0,T_(K-1)],       s0=t0-L/n,

lies inside [a,T]. Its length is at most 2L/n=2L^(-sigma).
Take one unit spatial/velocity direction e and define

    F_j(s)=E[J exp(i[n e.X_s+n(T_j-s)e.V_s])].          (PGB4.1)

For a fixed s these phases form the packet PGB2.1 with unit spacing
in e.V_s. The shared carrier includes the arbitrary position term.
Every active phase velocity frequency has magnitude at most 2L.

The bounded free-characteristic test cancels transport exactly:
the derivative of n(T_j-s) is -n. Its remaining drift is only the
actual collision generator. Thus F_j is absolutely continuous and

    |F_j'(s)|=|int (1-cos(n(T_j-s)e.w))
                E[J k_s(w) psi_j(s)]nu(dw)|

almost everywhere, with the equality understood at the level of
the complex derivative up to its harmless minus sign. No velocity
first moment is required: cancellation is performed before expectation.

Keep each component only until its own time T_j. Minkowski for the
staggered endpoint vector, PGB2.3 at s0 with C=J, and the FULL-row
version of PGB3.2 give

    (sum_j |F_j(T_j)|^2)^(1/2)
      <=(sum_j |F_j(s0)|^2)^(1/2)
           +int_(s0)^(T_(K-1))
                  (sum_j 1_(s<=T_j)|F_j'(s)|^2)^(1/2)ds
      <=C K^((1-theta)/2)
              +C Lambda L^sigma (2L^(-sigma))K^((1-theta)/2).

Since F_j(T_j)=E[J exp(i n e.X_(T_j))], this proves

    sum_(j=0)^(K-1) |E[J exp(i n e.X_(T_j))]|^2
                                   <=C K^(1-theta).   (PGB4.2)

In particular the fraction of these K equally spaced focus times
at which a single spatial mode has tag correlation at least b>0
is at most C b^(-2)K^(-theta). One cannot refocus ONE fixed mode at
every 1/n-spaced time throughout its kinetic window while keeping
a fixed nonzero tag bias, under the actual stable and moment bounds.

This remains true for a fully correlated phase prior and a nonlinear
bounded common-state coefficient selector. It does not assume a
product architecture or that the coefficient itself has sparse modes.

## PGB5. A short-window averaged consequence and its provenance

Applying PGB4.2 at translated focus grids, and averaging the common
offset over [0,1/n], bounds the integral over a window of length
K/n comparable to n^(-sigma/(1+sigma)) by

    int_window |E[J exp(i n e.X_t)]|^2 dt
       <=C n^(-sigma/(1+sigma)) n^(-theta/(1+sigma)).   (PGB5.1)

All grids have their initial buffer s0 inside a fixed slightly
larger interval, so the same constants apply. Covering a fixed
physical interval by these windows gives a positive Fourier decay
power. This is consistent with the already proved GFD theorem;
no improvement over its optimized structural exponent is claimed.

The additional useful form here is PGB3: it controls ARBITRARY
bounded original coefficient weights in a dense arithmetic focal
packet. GFD's bounded-C2 velocity test hypothesis alone would not
permit inserting such a rough history-dependent coefficient weight.

## PGB6. What remains before this becomes a color-energy argument

The packet estimate excludes simultaneous fixed-strength copies in
the displayed linearly spaced phase family. It also excludes a
rapid repeated-write schedule for one fixed spatial Fourier mode.
It does not rule out a code spread over dense nonarithmetic packets,
or a collective nonlinear decoder whose individual Fourier
correlations all vanish. Rajchman spatial tags are not excluded by
controlling any finite collection of individual biases.

The exact unresolved step is to transfer the small ORIGINAL color
jump energy into a bound on such collective write/read operations.
PGB3 pays coefficient forcing by epsilon^2, not by that vanishing
energy. Its actual-prior Gram estimate prevents a casual appeal to
arbitrary phase correlations from restoring K independent constant
biases, but it does not identify or control the full nonlinear
posterior transition action. No general Holder conclusion follows.
