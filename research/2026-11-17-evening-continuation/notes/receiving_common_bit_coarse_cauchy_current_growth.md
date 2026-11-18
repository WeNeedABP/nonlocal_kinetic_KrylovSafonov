# A common-bit coarse Cauchy experiment with square-root copy-current growth

Date: 2026-11-18 UTC. Author: /root/receiving_exit.
Identifier: **CCG28**, version 2.
Version 2 makes the final comparison class explicitly uniformly
bounded on the declared coarse regime. Exact version 1 is preserved.
Status: proved full one-dimensional Cauchy-mark current calibration
for a genuine shared-original-bit conditional product. It excludes
a proposed dimension-free COARSE bound from one-bit information
alone. It is not an obstruction to a square-root-in-k coarse bound,
a complete rectangle identity, or a native future-strip argument.

The vertical jump current below uses the entire sigma=1 stable
generator. No isotropic stable kernel in dimension k is substituted:
the k-copy operator has one-coordinate jump blocks.

## 1. Exact experiment and the current to be tested

Let

    f_s(v)=s/[pi(s^2+v^2)],       s>0,

be the centered Cauchy probability density. Normalize the full
increment-even stable generator L by

    Fourier(Lf)(xi)=-|xi| Fourier(f)(xi).

Equivalently its paired Levy measure is a positive structural
multiple of |w|^(-2)dw. Since Fourier(f_s)=exp(-s|xi|),

    L f_s=partial_s f_s.                            (CCG1)

Fix constants

    A0=a-c,    A1=a+c,    a>c>0,
    0<=theta<A0.

Choose one immutable original bit I with probabilities 1/2,1/2.
Conditional on I=i, take k independent observations with density
f_(1+sigma_i epsilon), where sigma_0=-1, sigma_1=1 and
0<epsilon<=1/2. Thus

    P_i(v_1,...,v_k)
          =(1/2) product_j f_(1+sigma_i epsilon)(v_j).

Let P=P0+P1, u=P1/P, and define the exact binary Shannon overlap

    h_k(epsilon)=int P[-u log u-(1-u)log(1-u)].        (CCG2)

The PHYSICAL vertical current uses rate A_i on every coordinate
of color i. The common auxiliary copy uses rate theta on every
coordinate, without conditioning its rate on I. All factors and
the original prior are retained.

By CCG1, these current pairings are derivatives of the Cauchy
scale parameters. If the two scales are s-epsilon,s+epsilon,
a common dilation of all observations gives

    H_k(s,epsilon)=h_k(epsilon/s).

Consequently, at s=1,

    current_physical=(c-a epsilon)h'_k(epsilon),
    current_copy=-theta epsilon h'_k(epsilon),

and the exact copy-minus-physical current is

    J_k=[c-(a-theta)epsilon] [-h'_k(epsilon)].        (CCG3)

These pairings are absolutely finite. Each scale score
partial_s log f_s lies between -1/s and 1/s. The likelihood
ratio of the two scale densities is bounded above and below
at every fixed epsilon, so the finite-k binary gradients
have finite bounds.

## 2. Uniform coarse entropy and the sharp derivative scale

There exist numerical constants eta0,c1,C1>0 such that whenever

    0<epsilon<=eta0,
    k epsilon^2<=eta0^2,

one has

    log 2-C1 k epsilon^2 <=h_k(epsilon)<=log 2,
    c1 k epsilon <=-h'_k(epsilon)<=C1 k epsilon.      (CCG4)

The proof below uses an exact binary-channel representation,
not an asymptotic normality assertion.

Set d=atanh(epsilon), b=sqrt(1-epsilon^2), and for one observation
write x=log(|v|/b). Its sign is uniform and independent of I, so
it conveys no information about I. Conditional on I=sigma,
the density of x is

    1/[pi cosh(x-sigma d)].

With T=tanh x, this becomes

    q_sigma(t)=sqrt(1-epsilon^2)
                  /[pi(1-sigma epsilon t)sqrt(1-t^2)],
                       -1<t<1.                    (CCG5)

Write R=|T| and B=sign(T). The magnitude R has the SAME density
under both original bits,

    m_epsilon(r)=2sqrt(1-epsilon^2)
          /[pi(1-epsilon^2 r^2)sqrt(1-r^2)],
                          0<r<1,                  (CCG6)

while, conditional on R=r and I=sigma,

    Pr(B=b | I=sigma,R=r)=(1+sigma b epsilon r)/2.   (CCG7)

Thus R is independent of I, and B is a binary symmetric channel
with correlation epsilon R. For k copies, the R_j are independent
with density m_epsilon, and the B_j are independent given I,R.
The transformation depends on epsilon but is invertible for
each epsilon, so the equality of the entropy functions is exact.

Put h_B(t)=h((1+t)/2). A binary symmetric channel with correlation
t has capacity

    log 2-h_B(t)<=C t^2,    |t|<=1/2.

For fixed magnitudes R, conditional independence gives

    I(I;B_1,...,B_k | R)
        <=sum_j [log 2-h_B(epsilon R_j)]
        <=C k epsilon^2.                           (CCG8)

Averaging proves the first inequality in CCG4.

## 3. Derivative: channel strength versus magnitude-law change

First hold all magnitudes R fixed. Let H_R(epsilon) be the
conditional entropy of I after observing the k signs.

For one coordinate j, let m be the posterior mean of the bit
after observing all OTHER signs. When only its channel strength
t_j varies, the exact conditional-entropy identity is

    H_after_j=H_without_j+h_B(t_j)-E h_B(m t_j).

Since h'_B(t)=-atanh(t),

    -partial_(t_j) H
         =atanh(t_j)-E[m atanh(m t_j)].              (CCG9)

The power series of atanh gives, for 0<=t_j<=1/2,

    t_j[1-E m^2]
        <=-partial_(t_j) H
        <=t_j/(1-t_j^2).                            (CCG10)

The bit is initially balanced. Its posterior satisfies

    E m^2<=2 I(I;other signs | R)
                   <=C k epsilon^2,                (CCG11)

because the binary relative entropy to the balanced prior is
at least m^2/2, and CCG8 applies to the other coordinates.
Choose eta0 so that the last bound is at most 1/2.
Since t_j=epsilon R_j,

    (epsilon/2) sum_j R_j^2
        <=-partial_epsilon H_R
        <=C epsilon sum_j R_j^2.                    (CCG12)

It remains to differentiate the actual distribution of R.
Its exact logarithmic derivative is

    ell_epsilon(r)
      =-epsilon/(1-epsilon^2)
                    +2epsilon r^2/(1-epsilon^2 r^2),

so

    |ell_epsilon(r)|<=C epsilon,
    int ell_epsilon(r)m_epsilon(r)dr=0.             (CCG13)

For coordinate j, subtract H_without_j, which is independent
of R_j. The difference satisfies

    |H_R-H_without_j|
       =I(I;B_j | other signs,R)
       <=log 2-h_B(epsilon R_j)<=C epsilon^2.       (CCG14)

Therefore the magnitude-law derivative contributes in absolute
value at most C epsilon^3 per coordinate, or C k epsilon^3
in total. This subtraction is essential: a crude bound by log 2
would leave an artificial order k epsilon term.

Finally m_epsilon(r)>=sqrt(1-epsilon^2)m_0(r), and

    int_0^1 r^2 m_0(r)dr=1/2.

The expectation of sum R_j^2 is bounded below by a fixed
positive multiple of k and above by k. Combining CCG12--14,
and reducing eta0 if necessary, proves the derivative bounds
in CCG4.

Every differentiation is legitimate at fixed k and epsilon:
the channel scores are bounded, the m_epsilon score is bounded,
and the finite binary entropies and their displayed derivatives
have the stated integrable bounds.

## 4. Consequence in a genuinely coarse regime

Fix eta>0 small enough in terms of eta0,a,c,theta, and set

    epsilon_k=eta/sqrt(k).

Then all k satisfy

    h_k(epsilon_k)>=c0>0,
    I(I;all observations)<=C eta^2,                 (CCG15)

while CCG3--4 give

    J_k>=c2 eta sqrt(k).                            (CCG16)

The constants c0,c2 are independent of k. The common-copy
contribution itself obeys

    0<=current_copy<=C theta k epsilon_k^2
                            <=C theta eta^2.        (CCG17)

Thus the physical entropy debit is responsible for the growing
contrast current. Even while the total one-bit information is
small and the entropy remains uniformly coarse, the contrast
current is not bounded by a dimension-free multiple of that
information, its square root, the overlap, or another function
uniformly bounded on the stated coarse regime. No assertion is
made about arbitrary singular functions of an information value.

The example does NOT rule out a bound of order sqrt(k) in this
restricted regime. Such an improvement over a global order-k
relative clock remains mathematically meaningful.

## 5. One common kinetic row and actual original-color copies

The different conditional coefficients in Section 1 can be realized
without assigning different phase laws to the two colors.

Work in original kinetic dimension d=1. Choose two distinct spatial
slices x_0^zeta=-zeta and x_1^zeta=zeta. Let a_zeta(x) be one smooth
bounded positive function taking the values A_i on those slices.
The common full stable row is

    q_zeta(x,v,w)=a_zeta(x).                         (CCG18)

It is increment-even, lies between A0 and A1, and has rank-one
Hilbert factorization with a bound independent of zeta and k.
The actual kinetic law can be defined by

    dX=V dt,        dV=a_zeta(X)dL_t,

where L is a symmetric Cauchy process. The coefficient is smooth,
globally Lipschitz after a harmless fixed cutoff in x, and bounded.
The compensated small-jump equation is constructed by the usual
L2 Picard iteration; its finitely many large jumps are then inserted
successively. This gives the actual common phase process.
Cauchy scaling yields exactly the row CCG18.

For the initial original-color laws, take x=x_i^zeta and velocity
density f_(1/2+sigma_i epsilon). Observe with a fixed product kernel:
a nondegenerate Gaussian in x and f_(1/2) in v. The observed colored
densities are exactly

    P_i^zeta(x,v)
       =(1/2)g(x-x_i^zeta) f_(1+sigma_i epsilon)(v).

The velocity coefficient moments at this initial snapshot are
A_i P_i^zeta because q_zeta is A_i on the actual source slice.
Take k independent complete copies CONDITIONAL ON THIS SAME
original bit. Their phase generator is the sum of the k original
one-coordinate stable jump blocks. There are no independent
copy bits and no evolving-prior normalization.

As zeta tends to zero, the extra spatial observation carries
vanishing information, and both the entropy and the vertical
copy/physical current pairings tend to Section 1's values.
At every fixed k this follows directly by dominated convergence:
the velocity likelihood ratios and scale scores are bounded;
the Gaussian spatial log ratio grows only linearly in x with
coefficient O(zeta). All required Gaussian moments are finite.
Choose zeta=zeta_k>0 sufficiently small to retain half the lower
bound CCG16 and a fixed positive entropy lower bound.

The common row is perfectly legitimate at every positive zeta_k.
No coefficient is assigned two values at a coincident phase point.
The future process follows this one common row and unchanged
original bit; it is not replaced by a permanently color-dependent
constant-rate process. Only its exact initial VERTICAL current
is computed above.

## 6. Exact scope and remaining uses

CCG28 is a full sigma=1 vertical stable-current test, not merely
a formal local Gaussian Hessian. It uses all compensated marks
and has no cutoff or receiving deletion. Its observation is the
declared product Gaussian-in-x/Cauchy-in-v channel.

It does not calculate an entire two-oblique FRA rectangle,
the full kinetic transport commutator, or a time-integrated
native W ledger. It does not assert that the close spatial
slices satisfy the particular normalized separated-anchor
geometry of the Holder contradiction. These restrictions matter.

What it settles is a proposed shortcut: common-bit conditional
independence plus a uniformly positive coarse Shannon overlap
does not by itself make the instantaneous coefficient contrast
current dimension-free in the number of copies. Exact score
centering removes the artificial magnitude-law term, but the
genuine order sqrt(k) term remains.

Next action: if pursuing a product improvement, prove a
restricted coarse sqrt(k) estimate with its full auxiliary
geometry and transition to the finer regime, or introduce an
actual native-history restriction that excludes this experiment.

Version 1 is preserved at
../versions/receiving_common_bit_coarse_cauchy_current_growth_v1.md,
blob aa890884c0a052485e4a8b051bbbd198b7d5ed96.
