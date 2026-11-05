# The exact factorial count envelope and its generation threshold

Date: 2026-10-26. Author: `/root/assignment_coupling`.
Status: auxiliary refinement, self-checked; independent audit requested.
Input: `factorial_virtual_genealogy_color_budget_20261026b.md` (FVG),
frozen e7ac55a09674d58da7937fde3d382fe1270369c1. Its Markov, hereditary
killing, original source, and full-channel premises are unchanged.

This note optimizes only the scalar count estimate in FVG. It does not
provide a projected occupation overlap theorem or a kinetic example
which saturates the count estimate.

## FPE1. Exact optimal envelope

Fix mu>0, n>=1, 0<delta<1, and write P for a Poisson(mu) variable.
Choose the integer j>=0 and alpha in [0,1] such that

    delta=P(P>=j+1)+alpha P(P=j).                       (FPE1.1)

At a tail endpoint either adjacent choice gives the same formulas.
Let p_mu(k)=P(P=k), interpreted as zero for k<0, and let
Q_mu(k)=P(P>=k), interpreted as one for k<=0. Define

    R_(mu,n)(delta)
       =Q_mu(j+1-n)+alpha p_mu(j-n).                   (FPE1.2)

For every coupling of 0<=G<=1 and a count N stochastically dominated
by P, with E G<=delta,

    (n!/mu^n) E[G binom(N,n)] <= R_(mu,n)(delta).       (FPE1.3)

Moreover R is the optimal bound when the only information is this
count domination and the scalar first-moment constraint.

Proof. Let w(k)=binom(k,n), with value zero for k<n. For every a>=0,

    E[G w(N)]<=a delta+E(w(N)-a)_+
                    <=a delta+E(w(P)-a)_+.

Take a=w(j). The variable

    G_*=1_(P>=j+1)+alpha 1_(P=j)

has expectation delta and attains the right side, since w is increasing
and its possible initial plateau causes no error. Thus it is an
optimizer. The shifted factorial identities are

    E[binom(P,n)1_(P>=j+1)]
             =(mu^n/n!) Q_mu(j+1-n),
    E[binom(P,n)1_(P=j)]
             =(mu^n/n!) p_mu(j-n).

Their proof is the termwise identity
binom(k,n)e^(-mu)mu^k/k!=(mu^n/n!)e^(-mu)mu^(k-n)/(k-n)!
for k>=n. This proves FPE1.2--3 and optimality. In particular 0<=R<=1,
with continuous endpoint conventions R(0)=0 and R(1)=1.

The normalized factorial-biased Poisson law is simply n+Poisson(mu).
Formula FPE1.2 is therefore an ordinary Poisson upper-tail probability,
with a fractional boundary level, after shifting the original rare
count threshold down by n. It is not an assumption that G and N are
independent.

## FPE2. Consequence for actual virtual genealogy

Retain FVG's mu=qT_b, A_n=T-nT_b/(n+1), initial probability population,
delta=c+eT, and ideal n-th born mass

    b_n=(gamma T_b)^n/n!.

The exact FVG product and source bound immediately give

    c_n <= b_n [R_(mu,n)(delta)+e A_n]
         <= b_n [R_(mu,n)(delta)+delta].               (FPE2.1)

If the actual born mass is at least p_n b_n, then

    c_n/m_n <= p_n^(-1)[R_(mu,n)(delta)+delta].         (FPE2.2)

The further normalized first-color/source budget is at most this plus
eT<=delta. FVG4 supplies p_n>=p>0 for its fixed interior-box insertion
geometry and a sufficiently short structural horizon, uniformly in n.
No lower bound for a different receiver geometry is inferred.

## FPE3. Almost the full rare-count threshold is admissible

For fixed mu>0, delta tending to zero gives

    j=(1+o(1))L/log L,      L=log(1/delta).

This follows from the elementary Poisson tail asymptotic
log(1/Q_mu(j))=j log j+O_mu(j); the adjacent tail endpoints in FPE1.1
have the same leading term. Let n=j-k, where k is an integer and n>=1.
Then exactly

    Q_mu(k+1)<=R_(mu,n)(delta)<=Q_mu(k).               (FPE3.1)

Consequently any choice k=k(delta) tending to infinity, with j-k>=1,
makes R tend to zero. Under a uniform p_n>0 this gives vanishing
normalized actual color for

    n=j-k(delta).

For example n=j-ceil(sqrt(j)) is permitted. More precisely its count
envelope is at most

    exp[-(1+o(1))sqrt(j) log(sqrt(j))].                (FPE3.2)

For fixed 0<a<1 and n=floor(aL/log L), this recovers

    R_(mu,n)(delta)=delta^(1-a+o(1)),                 (FPE3.3)

and hence FVG's power estimate. The exact formula additionally resolves
the near-critical regime that the elementary rising-factorial split
does not efficiently capture.

Conversely, if j-n is bounded above along a sequence, then R is bounded
below by a fixed strictly positive Poisson tail. Thus first color tending
to zero cannot be guaranteed solely from count information if n reaches
within a bounded number of the rare-count threshold. This is a limitation
of this abstract envelope, not a proof that kinetic colors achieve it.

At every fixed delta the chosen n is finite. All original-law, retained
overshoot, finite-cutoff, and common-clock requirements in FVG remain
necessary. In particular this optimization does not authorize a uniform
infinite genealogy, an uncontrolled pure-cutoff receiving hole, or a
new occupation-overlap assertion.
