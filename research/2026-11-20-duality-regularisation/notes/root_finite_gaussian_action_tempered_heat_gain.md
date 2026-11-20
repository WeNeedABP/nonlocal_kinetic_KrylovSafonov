# Finite Gaussian height action controls heat gain of the tempered pair

Date: 20 November 2026. Author: `/root`.
Identifier: **FCI34**.
Status: complete finite-channel inequality and all-scale heat-Fisher
representation; independent written audit requested. No kinetic
history absorption or unrestricted target resolution is claimed.

## 1. One incoming observer and the genuine finite action

Use FCH34's complete finite common-channel setup, exact version
**1ca0462642aaafe0772c3341afc44a5672f9162f**, at bounded positive native
heights u_i and exponent p>0. Let a_i be the incoming observed feature
densities, e=sqrt(a_0a_1), E=int e, and

    T_i=e/(2a_i), eta=1/(p+1).

Let S_i be the ACTUAL optimal tests of the post-jump populations for
the common translation probability channel G. Let E^+ be its genuine
finite post-jump Hellinger overlap. The action is

    A_G=E^+-E-D_G,
    D_G=sum_i int F'(u_i)(G u_i-u_i) K_C^*T_i dmu.

FCH proves A_G=B_G+C_G>=0, with the full height Bregman B_G and
nonnegative finite channel gap C_G. The next inequality supplies a
quantitative lower bound for this SAME action, not another reserve
to be added to it.

Define the tempered observed populations

    b_i=e^(1-eta) a_i^eta,
    b_0=a_0^((1+eta)/2)a_1^((1-eta)/2),
    b_1=a_0^((1-eta)/2)a_1^((1+eta)/2).              (FCI1)

Their geometric mean is exactly e, and their log likelihood ratio
is eta times that of the original pair. In particular H(b_0,b_1)=E,
where H(f,g)=int sqrt(fg). Weighted AM--GM bounds their masses by the
original finite feature masses.

Write G_* for the FORWARD convolution, G_*b(y)=int b(y-Dw)G(dw).
Then

    A_G >=(p+1)[H(G_*b_0,G_*b_1)-H(b_0,b_1)]>=0.    (FCI2)

It holds for every p>0 and every common translation probability G;
symmetry and Gaussianity are not needed until the heat formula below.

## 2. Direct scalar proof, with all factors retained

Pull the post-jump test back through the common physical translation,
as in FCH4. At each original sender z, original observation y, and
original mark w, put u'=u_i(z+Dw). The finite source-subtracted
integrand, before its constant -(p+1)E, is

    (u')^(-p) S_i(y+Dw)
           +p u_i(z)^(-p) T_i(y) u'/u_i(z).

Minimizing in the positive scalar u'/u_i(z), or using weighted Young,
gives the pointwise lower bound

    (p+1)F(u_i(z)) T_i(y)^(1-eta) S_i(y+Dw)^eta.    (FCI3)

The true receiving height is never replaced in the action. Minimizing
over an unconstrained scalar only gives a lower bound for it; all
global consistency conditions on the height field remain in force.

Integrate the original sender and observation. Its source factor is

    a_i T_i^(1-eta)=2^(eta-1) e^(1-eta) a_i^eta
                   =2^(eta-1)b_i.                  (FCI4)

Pushing the common G to that factor gives

    A_G+(p+1)E
       >=(p+1)2^(eta-1) int sum_i (G_*b_i) S_i^eta.

The ACTUAL post tests satisfy S_0S_1=1/4. Therefore pointwise AM--GM
gives

    sum_i (G_*b_i)S_i^eta
       >=2^(1-eta)sqrt((G_*b_0)(G_*b_1)).           (FCI5)

The powers of 2 cancel exactly, proving the first inequality FCI2.
The second is ordinary data processing for Hellinger overlap under
the same mass-preserving common channel. No negative entropy or
unweighted source term was discarded.

At the finite common-carrier cap, the tests are bounded and every
pullback and integration is justified directly. Positive/integrable
limits may then be taken in the same order as FCH; this theorem does
not authorize replacing its incoming populations with those of an
operational bridge.

## 3. Gaussian heat representation

Let G_Q=N(0,c_-Q I_d), with physical direction D, and let P_l be
Gaussian convolution of ACTUAL increment covariance l DD^T. Thus
its generator in l is (1/2)Delta_D. Put

    b_(i,l)=P_l b_i, e_l=sqrt(b_(0,l)b_(1,l)).

The ordinary Hellinger heat identity is

    d/dl H(b_(0,l),b_(1,l))
       =(1/8)int e_l |D^T grad log(b_(1,l)/b_(0,l))|^2. (FCI6)

The coefficient 1/8 uses actual covariance l, not heat matrix l.
For completeness, differentiating H gives one quarter times the
integral of e_l times the sum of the two density Laplacians divided
by their densities. Integrating the logarithmic Laplacians by parts
subtracts one half the squared sum of the two scores, leaving one
half the squared score difference. Their product is 1/8.

At the present positive Gaussian observation and finite cap one may
first localize, or regularize by a common small positive Gaussian
mass, apply this identity on a finite l interval, and pass its
nonnegative dissipation. It also follows from the usual monotone
heat-entropy chain rule for positive finite densities. No density
of the underlying original kinetic law is needed.

Combining FCI2 and FCI6 gives

    A_(G_Q)>=(p+1)/8 int_0^(c_-Q) dl
            int e_l |D^T grad log(b_(1,l)/b_(0,l))|^2. (FCI7)

For the original Gaussian clock measure
nu_a(dQ)=c_a Q^(-1-a)dQ, a=sigma/2 in (0,1), Tonelli yields the exact
all-scale consequence

    int_0^infinity A_(G_Q) nu_a(dQ)
      >= (p+1)c_a c_-^a/(8a)
          int_0^infinity l^(-a) dl
             int e_l |D^T grad log(b_(1,l)/b_(0,l))|^2. (FCI8)

Indeed int_(l/c_-)^infinity nu_a(dQ)=(c_a/a)c_-^a l^(-a).
The physical branch coefficient c from FCH11 multiplies BOTH sides
once when used in its rectangle. The two finite positive reserves
B_G and C_G are spent together on FCI8; neither is also retained as
an independent additional payment without splitting the allocation.

## 4. Exact relevance and limits

FCI8 is a source-sensitive velocity regularisation estimate for a
tempered pair of ACTUAL observed populations. It has the complete
stable scale integral, while retaining the original native receiving
heights in the action that pays it. The pair is defined at the
physical base observer before the common Gaussian jump.

This is not heat gain of the original untempered pair unless eta=1
in an appropriate limiting formulation. Nor is it the isolated
infinitesimal Renyi quantity N_p. The repository's N_p-only heat-gain
counterdiagnostics do not contradict FCI2, which spends the entire
finite height action and uses the precisely tempered populations.

The next action is to compare the residual operational matrix history
with the heat-Fisher integral in FCI8 and the remaining unspent
reserves, at the SAME base observer and on the original Palm carrier.
The newly derived residual-to-common-Gaussian comparison removes one
carrier mismatch but still has a clock-shape/logarithmic multiplicity.
FCI8 does not yet absorb that multiplicity or produce spatial
regularity by itself; the kinetic transport/observer-age step remains
an explicit obligation.
