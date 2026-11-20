# Receiving heat promotion retains a source covariance and an odd-centre obstruction

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **RHP34**.
Status: exact semigroup identity, same-carrier energy bound and a
qualified functional diagnostic. It is not a counterexample to the
native theorem or to an estimate using the complete actual forward law.

Inputs read: BCR34 **2f29eb2ea46a39aad421848336542c2231ced53c**;
PFR34 **c4a31c4f62e1f4e3e0adf9e08c9aeda5859064f4**;
RPR34 **8b5104804d244ab94f9702aa14a9b06238b33dad** and its audit;
RSP34 **b9f2b34579eeefcb9d961eb77d5a1f7b506b0e87**;
and the complete QPD source **4a6b337eb1df522ac9150b041a67d0f05e910099**.
The purpose is to test specifically whether raw source/receiving
purity promotes the full-current dual relation to complete fibres.

## 1. Exact commutation identity

Work on one velocity fibre. Let `P_Q=exp(Q Delta_v)`, so its
increment is a centred Gaussian of covariance 2Q I. For bounded
functions U,V and |s|<=1 define

    D_Q=(P_Q-I)U+s(P_Q-I)V.                       (R1)

The full-increment parallel relation implies D_Q=0 at its source
centres for every Q, but the following calculation does not assume
that relation. Since P_Q P_R=P_(Q+R),

    P_Q D_R(z)
       =D_(Q+R)(z)-D_Q(z)
          +P_Q[(s(.)-s(z))(P_R-I)V(.)](z).        (R2)

The last sign is PLUS. To check it, the difference of the first two
right-hand terms is `(P_Q(P_R-I)U)+s(z)P_Q(P_R-I)V`; replacing the
frozen s(z) by the receiving s inside P_Q adds exactly the displayed
covariance. There is no source derivative or coefficient regularity
assumption in this identity.

In the native full-current notation,

    U=Bbar-Abar,       V=Abar-tau chi W_j,
    s=1-2r.

Thus R2 retains the genuinely tau-weighted receiving W term. A
bound for raw receiver purity does not delete that term.

## 2. What same-carrier energy actually pays

Let mu be a positive SOURCE measure of finite mass. Suppose its
original jump kernel has the uniform lower stable bound. Gaussian
comparison gives

    int mu P_Q|s(.)-s(source)|^2
        <=C Q^(sigma/2) int mu int K|delta_w s|^2dw.          (R3)

Consequently Cauchy--Schwarz bounds the integrated absolute covariance
in R2 by

    C Q^(sigma/4) sqrt(E_s)
                  [int mu P_Q|(P_R-I)V|^2]^(1/2),            (R4)

where E_s is the original-source full receiving energy in R3.
The second factor has not been changed to an unweighted coefficient
norm or a different posterior carrier.

For completeness an additional SAME-CARRIER native-field square
resource would give a precise, but still nonvanishing, improvement.
Let I be the immutable label on this source, put

    F_W=E|W(source)-I|^2,
    E_W=int mu int K|delta_w W|^2dw,

and assume both quantities are actually available on this carrier.
Jensen and Gaussian comparison give, for every S>0,

    E P_S|W(receiving)-I|^2
                               <=2F_W+C S^(sigma/2)E_W.

Applying this with Q and Q+R, and subtracting the SAME source label,
yields

    int mu P_Q|(P_R-I)W|^2
                    <=C F_W+C(Q+R)^(sigma/2)E_W.             (R5)

If |Abar|<=H, R4 is therefore at most

    C Q^(sigma/4)sqrt(E_s)
       {H sqrt(mu(total))
         +tau chi sqrt[F_W+(Q+R)^(sigma/2)E_W]}.             (R6)

When all three source resources are O(alpha), the second contribution
is O(tau*alpha), not O(alpha) uniformly in tau. This is the exact
large-multiplier cost retained by this particular promotion argument.

These statements are conditional on a genuinely common carrier.
In particular, GST's LIVE posterior in its constraint is not silently
replaced by RPR's conservative posterior, and a W square resource
proved only before an exit is not automatically a global conservative
resource. Such identifications would require their own paid transfer.

## 3. Even perfect purity does not turn signed receiving means into absolute control

In dimension one take

    s=1,       U=0,       V(v)=sin v.

Then

    D_Q(v)=(exp(-Q)-1)sin v,
    D_Q(0)=0 for EVERY Q>0.

At the source centre zero the complete second-difference residual
also vanishes for every increment, because sin is odd there. Yet
for Q,R>0,

    P_Q|D_R|(0)
       =(1-exp(-R)) E|sin(sqrt(2Q) Z)|>0.         (R7)

R2 is exact and has zero covariance here: it controls only the signed
mean P_Q D_R(0)=0. Source and receiving purity are perfect because
s is constant. Any pathwise purity assertion about that constant
colour is likewise perfect; it does not control the missing odd part.

The same defect persists with strictly positive source densities.
Take mu_epsilon to be a centred Gaussian of variance epsilon^2.
Its integrated original stable absolute second-difference residual
is O(epsilon):

    int mu_epsilon(dv)int |delta_w^2 sin v|nu(dw)
       =2 int|sin v|mu_epsilon(dv)
                               int(1-cos w)nu(dw)=O(epsilon).

But `int mu_epsilon P_Q|D_R|` converges to the positive number in
R7. Thus positivity of each prelimit source density, without a
quantitative source-to-receiver comparison, is not sufficient.

To see the large-multiplier scale, write W=-V/(tau chi) and Abar=0.
The nonnegative own-field surrogate `F=1/(tau chi)+W` has source
size 1/(tau chi). Its normalized size F/alpha stays bounded when
alpha*tau*chi is bounded below. Hence the odd-centre example is not
removed merely by imposing a bounded first normalized height at its
source. This surrogate is only a functional diagnostic: it is NOT
asserted to be the repository's literal global native field, to have
two native anchors, or to solve their actual forward-law experiment.

## 4. Exact remaining input

RPR/RSP and maximal posterior purity are valuable actual-law
information, but their inequalities alone do not promote a weighted
curvature residual to all receiving centres. R2 shows the retained
covariance; R7 shows a separate signed-versus-absolute obstruction
even when that covariance is zero. An actual finite-jump or kinetic
regularization argument must use the forward law to supply more
source-centre dispersion, or exploit an additional signed cancellation
without making the absolute promotion.

The earlier QPD source makes a compatible distinction: a spatial
decoder is not an unobserved affine-velocity carrier, and its receiving
cohort comparison cannot be reversed through an added velocity
observation. The new polynomial decoder accuracy improves a rate in
that earlier problem, but does not remove its missing carrier premise.
