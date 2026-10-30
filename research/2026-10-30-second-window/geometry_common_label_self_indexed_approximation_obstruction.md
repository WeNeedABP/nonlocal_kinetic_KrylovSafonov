# Common labels do not give approximation under the matching indexed law

Date: 2026-10-30. Author: `/root/matrix_source_trace`.
Status: rigorous STATIC interface counterdiagnostic. All component laws have
both tags, one common Borel spatial label, a uniform positive Frostman bound,
and a suitably weighted mixture has an OLU-type logarithmic noisy-risk rate.
Nevertheless the n-th prescribed continuous corrector fails to approximate
the label under the n-th law. No kinetic equation or stable generator is
asserted. This is not a counterexample to the authoritative Holder target.

## CSI1. Statement

Let g_1,g_2,... be ANY prescribed sequence of continuous real functions
on K=[-1,2]; it may be a universal countable smooth dense family. Fix
0<eta<1, theta>0, and arbitrary prescribed finite positive costs C_n.
There exist tagged probability measures P_n on K times {0,1}, fixed
weights w_n>0 with sum w_n=1 and sum w_n C_n<infinity, and one Borel
function chi:K->{0,1}, such that:

1. Every P_n gives each tag mass 1/2 and has I=chi(X) almost surely.
2. Their spatial marginals satisfy the SAME bound
   rho_n(B(x,r))<=C r^gamma for a fixed gamma>0.
3. For P=sum_n w_n P_n and an independent standard Gaussian G,

       E_P Var(I | X+rG)<=C_theta [log(1/r)]^(-theta)

   for all sufficiently small r>0.
4. The matching corrector always has a fixed error:

       E_(P_n)|g_n(X)-I|>=(1-eta)/2.                  (CSI1)

5. The P_n converge weakly to a law with the same spatial marginal in
   both tags. Thus the common-label property need not pass when the
   index itself escapes to infinity.

The constants in item 3 are finite and may depend on the constructed
weights and separations. The construction is compatible with any one
countable collection of additional finite cost constants per index by
including a diagonal sum of them in the weights, as in CCL1.

## CSI2. A thin Cantor set with a null difference set

Choose an integer R>=5 and let C be the base-R Cantor set with digits
0 and R-1, contained in [0,1]. Give its level-k intervals equal masses
2^(-k), defining a probability nu. With

    gamma=log(2)/log(R)>0,

one has nu(B(x,r))<=C_R r^gamma. Indeed, for
R^(-k-1)<r<=R^(-k), a ball meets only a bounded number of level-k
intervals, each of mass 2^(-k); adjust the fixed factor R^gamma.

The compact difference set C-C is Lebesgue null. At level k it is
covered by at most 3^k intervals of length at most 2R^(-k), using the
three possible digit differences. Their total length is at most
2(3/R)^k, which tends to zero.

Consequently one can choose arbitrarily close distinct translations
of C whose compact supports are disjoint: avoid the null set C-C of
forbidden translation differences. One can also avoid every member
of a finite previously chosen collection of translates.

## CSI3. Choose paired translations against each prescribed corrector

Inductively choose a_n,b_n in (0,2^(-n)) so that all compact sets

    C+a_1,C+b_1,C+a_2,C+b_2,...

are pairwise disjoint and disjoint from C itself. At each finite step
only a finite union of translated null difference sets is forbidden,
so the choice remains possible in any nonempty open interval.
Uniform continuity of g_n on K permits the additional requirement

    sup_(x in C)|g_n(x+a_n)-g_n(x+b_n)|<eta.            (CSI2)

Choose b_n sufficiently close to a_n, avoiding the finitely many
forbidden null sets. Let nu_c be the translation of nu by c, and put

    P_n(dx,di)=(1/2)nu_(a_n)(dx)delta_1(di)
                         +(1/2)nu_(b_n)(dx)delta_0(di),
    chi=1_(union_(n>=1)(C+a_n)).

The countable union is Borel. Disjointness gives the common label
exactly, and translation preserves the uniform Frostman bound.
Coupling the two terms by the same x sampled from nu gives

    2 E_(P_n)|g_n(X)-I|
      =integral [|g_n(x+a_n)-1|+|g_n(x+b_n)|]nu(dx)
      >=1-integral |g_n(x+a_n)-g_n(x+b_n)|nu(dx)
      >=1-eta.

This proves CSI1. The argument does not require g_n to lie in [0,1].
Since a_n,b_n both tend to zero, P_n converges to

    nu(dx) tensor [(1/2)delta_0+(1/2)delta_1].

Its tag is independent of X, so its zero-noise binary risk is 1/4.
In particular the index-escaping limit is not covered by CCL's
fixed-component readability theorem.

## CSI4. Summable weights can still give the logarithmic noisy-risk rate

Let

    A_N=union_(n<=N)(C+a_n),
    B_N=union_(n<=N)(C+b_n),
    D_N=dist(A_N,B_N)>0,
    L_N=log(e/D_N).

If necessary replace D_N by min(D_N,1). The finite compact unions are
disjoint, so D_N>0. These separations decrease with N and tend to zero,
because D_N<=|a_N-b_N|<=2^(-N).

Choose positive unnormalized weights

    a'_n=2^(-n)/(1+C_n) L_n^(-theta),
    Z=sum_n a'_n,
    w_n=a'_n/Z.

Then Z is positive and finite, sum_n w_n C_n<infinity, and the tail
mass satisfies

    tau_N=sum_(n>N)w_n<=Z^(-1)2^(-N)L_(N+1)^(-theta)
                          <=Z^(-1)L_(N+1)^(-theta).    (CSI3)

Use the classifier assigning X+rG to the nearer one of A_N and B_N.
For a component n<=N it makes no error when |rG|<D_N/2. Discarding
the tail components costs at most tau_N, so the binary conditional
variance is at most

    tau_N+2 exp[-D_N^2/(8r^2)].                        (CSI4)

For small r choose the largest N with D_N>=sqrt(r). It is finite and
D_(N+1)<sqrt(r). The Gaussian term in CSI4 is at most 2exp[-1/(8r)],
while L_(N+1)>1+(1/2)log(1/r). Equations CSI3--4 give the stated
C_theta[log(1/r)]^(-theta) risk bound.

Thus the matching-law approximation failure is not removed merely by
adding the available type of positive Frostman control and logarithmic
noisy readability to the common-label premise.

## CSI5. Exact implication for the corrector program

For every finite Radon mixture measure on K, continuous functions are
dense in L1. Hence if the prescribed smooth family is uniformly dense
in C(K), some subsequence approximates chi in L1 of the MIXTURE.
Nevertheless CSI1 holds for each approximant under its OWN matching
component. The domination P_n<=P/w_n permits precisely this mismatch;
the inverse weights are not uniform.

CCL remains valid: a postlimit choice of any fixed index retains the
same chi on that index's law. What requires more information is the
assertion that choosing a good approximating FUNCTION also chooses a
law on which that SAME function is a good approximation. Uniform
integrability of all component occupations with respect to one measure,
a quantitatively controlled comparison of their laws, or a suitable
signed variational argument could supply such information. The static
construction does not rule out those actual-law mechanisms.
