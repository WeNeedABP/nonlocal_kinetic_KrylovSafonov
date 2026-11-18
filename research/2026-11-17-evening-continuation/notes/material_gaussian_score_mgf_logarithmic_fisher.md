# A no-floor Gaussian score MGF and logarithmic ambiguity-Fisher bound

Date: 2026-11-18 UTC. Author: /root/material_time.
Identifier: **LMF28**, version 1.
Status: complete auxiliary Gaussian theorem with explicit mass dependence.
It does not supply a positive physical Fisher fraction or a complete
kinetic current. No additive observation floor is used.

## 1. Exponential moment of a Gaussian-mixture score

Let mu be a finite nonnegative measure on R^n, with mass m<=1.
Let Gamma be a strictly positive ACTUAL covariance matrix and put

    Q(y)=int g_Gamma(y-z)dmu(z),     g=grad log Q.

Assume m>0; the zero-measure case is omitted by continuity when it is
multiplied by a vanishing risk. For any constant positive-semidefinite K,
set

    kappa_K=tr(K Gamma^(-1)).

If kappa_K=0 then K=0 and all score quantities below vanish. Otherwise

    int Q(y) exp[|g(y)|_K^2/(4 kappa_K)]dy<=sqrt(2).    (LMF1)

There are NO latent moment or density assumptions.

Proof. In the latent Gaussian observation Y=Z+Gamma^(1/2)N,

    g(Y)=-Gamma^(-1/2) E[N | Y].

The conditional statement is understood under mu/m. Convexity of
x->exp(|x|_A^2) and conditional Jensen bound the left side by

    m E exp[N^T A N/4],
    A=Gamma^(-1/2)K Gamma^(-1/2)/kappa_K.

A is positive-semidefinite with trace one. If its eigenvalues are r_j,
then

    E exp[N^T A N/4]=product_j(1-r_j/2)^(-1/2)
                          <=sqrt(2),

because product_j(1-r_j/2)>=1-sum_j r_j/2=1/2.
This proves LMF1, including arbitrary singular latent measures.
All Gaussian derivatives exist directly from convolution of a finite
measure; the conditional score numerators are finite at each output.

## 2. Domination by a powered density gives a logarithmic score bound

Let rho be any probability density, 0<p<=1, and let R be a nonnegative
integrable output density satisfying

    R<=rho^(1-p) Q^p,      E=int R.                   (LMF2)

Then E<=1 by Holder. If E>0, Holder and LMF1 give

    int R exp[p |g|_K^2/(4 kappa_K)]
       <=[int rho]^(1-p)
          [int Q exp(|g|_K^2/(4 kappa_K))]^p
       <=2^(p/2).                                    (LMF3)

Jensen with respect to the probability density R/E yields

    int R |grad log Q|_K^2
       <=4 kappa_K E
             [p^(-1)log(1/E)+(log 2)/2].              (LMF4)

This argument does not need to define or differentiate relative entropy;
in particular it has no hidden integrability hypothesis on log rho or
log R. Equivalently, where the relative entropies are written legally,
the domination gives
D((R/E)dy || Qdy)<=p^(-1)log(1/E).

The reference may be selected from the actual current law, provided
LMF2 is checked at that covariance. The theorem itself is a pointwise
covariance estimate and does not differentiate the reference.

## 3. Two colors and relative-color Fisher

Let Q_0,Q_1 be two Gaussian convolutions with the SAME Gamma and
individual masses at most one. Suppose, for BOTH i=0,1,

    R<=rho_i^(1-p) Q_i^p

with possibly different probability references rho_i. Put
d=grad log(Q_1/Q_0). Applying LMF4 twice and using
|g_1-g_0|_K^2<=2|g_0|_K^2+2|g_1|_K^2 gives

    int R |d|_K^2
       <=16 kappa_K E
             [p^(-1)log(1/E)+(log 2)/2].              (LMF5)

For example, if B=min(Q_0,Q_1), or
B=Q_0 Q_1/(Q_0+Q_1), then

    R=rho^(1-p)B^p

satisfies the two domination hypotheses with the SAME fixed probability
reference rho. LMF5 controls the stated score integral. For a nonsmooth
minimum it does not by itself identify or bound every switching-interface
term in the covariance derivative.

If each colored mass is only known to be at most M>0, divide Q_i by M
and R by M^p in this fixed-reference example. The resulting form is

    int R |d|_K^2
       <=16 kappa_K E
             [p^(-1)log(M^p/E)+(log 2)/2].            (LMF6)

The logarithm is nonnegative because E<=M^p.

## 4. Degree-one binary power: the leading p cancels

Let P=Q_0+Q_1 have total mass M in (0,infinity), and let

    u=Q_1/P, U=u(1-u),
    R=P U^p, E=int R,            0<p<=1.              (LMF7)

At a fixed covariance, put rho=P/M and q_i=Q_i/M. Then

    R/M=rho U^p<=rho^(1-p) q_i^p,       i=0,1.

Thus LMF5 applies to R/M and q_i. In particular

    int R |d|_K^2
       <=16 kappa_K E
             [p^(-1)log(M/E)+(log 2)/2].              (LMF8)

Now increase the covariance to Gamma+2sK, keeping the two latent measures
fixed. The exact common-heat identity is

    V_(p,K):=(d/ds)_(s=0) E(Gamma+2sK)
       =p int R [(1-p)+(4p-2)U] |d|_K^2.             (LMF9)

This follows by differentiating the concave binary function U^p:
-(U^p)''=p U^(p-2)[(1-p)+(4p-2)U].
For 0<p<=1 and 0<U<=1/4, the bracket is nonnegative and at most one.
Combining LMF8 and LMF9 gives the NO-FLOOR logarithmic bound

    0<=V_(p,K)
       <=16 kappa_K E
                 [log(M/E)+(p log 2)/2]
       =16 kappa_K E log[2^(p/2) M/E].               (LMF10)

The coefficient 16 does not deteriorate as p decreases to zero.
The trace kappa_K retains every actual phase dimension and covariance
eigenvalue. No latent phase moments, a common density, or a positive
lower prior mass are needed.

For BSH's bounded disjoint squared features, their two colored masses
sum to at most one. Hence one may use their actual M, or enlarge the
right logarithm by replacing M with one. For a product construction,
the same theorem holds in the full product phase dimension; it does
not remove the sum of the block leverage traces.

## 5. Legality and limiting order

The estimates are on any strictly positive covariance floor. LMF1
itself provides exponential score integrability. One may first truncate
the latent measures and use smooth output cutoffs to derive LMF9.
The displayed uniform score estimates then allow the cutoffs and latent
truncation to be removed at that fixed floor. Zero colored masses are
handled by the limiting zero-risk convention.

In an actual native application, any classical j limit and true
receiving sources still have their prescribed fixed-parameter order.
LMF10 is not an exchange of those limits with a vanishing covariance.

## 6. Exact Osgood implication and its missing kinetic premise

For clarity, suppose a separately proved FULL signed kinetic current
gave, with remaining age r=T-t and a constant mass bound M,

    E'(t)>=-(C/r)E(t)
             -(D/(k r))E(t)log(M/E(t)).               (LMF11)

Then Y=log(M/E) obeys

    Y'(t)<=C/r+(D/(k r))Y(t),

so, for D>0,

    Y(t)+Ck/D
        <=(T/r)^(D/k)[Y(0)+Ck/D].                    (LMF12)

This is the precise conditional Osgood comparison. A no-floor Gaussian
fine face may have a faster exponential rate and would then contradict
a suitable FULL lower current.

However, LMF11 does NOT follow from TCQ's residual physical
quadratic term of order 1/k. The actual shrinking covariance has its
own adverse common-heat derivative. Slowing its speed changes the
kinetic leverage normalization; typically a raw 1/k coefficient is
canceled by kappa^sigma comparable to k/r. Pure backward Gaussian
copying already has the critical Gaussian exponential scale.

Therefore no claim is made that the net exponent D/k tends to zero
in the existing native ledger. A genuinely positive physical Fisher
fraction, or another complete signed improvement, is still required.
LMF10 supplies the exact logarithmic score bound at that future use point.

## Provenance

AFI27 v1, blob 33bb6c600413908b6c9309a34a7afc7cbd3fc0ea, and its
independent audit da3c137783e53e8798f47981e3067e70a66e80bd were read
completely. AFI's result is a retained log-Hessian/heat interpolation,
including its explicit extra heat term. LMF1--10 use a different direct
Gaussian-score exponential moment and powered-density domination.
The exact common-heat formula agrees with AFI5 and is valid here for
the stated interval 0<p<=1.

No external regularity theorem or changed observation law is used.

Fixed authorized window:
2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
