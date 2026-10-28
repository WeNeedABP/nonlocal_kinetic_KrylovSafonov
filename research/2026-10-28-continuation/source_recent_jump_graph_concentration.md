# A whole monokinetic law would concentrate every recent-jump posterior

Date: 2026-10-28. Author: /root/source_geometry.
Status: complete necessary-condition theorem; independent audit requested.
This is not an exclusion of arbitrary Borel velocity graphs.

## RJG1. Actual hypotheses and the normalized postjump occupation

Let (X,V) be an actual conservative kinetic process on [0,T], with
continuous AC X, X'=V, and finite cadlag V. Suppose its jump compensator
contains a fixed nonzero finite channel J(w)dw dt, where J is an
integrable nonnegative density, and let q=integral J>0. For the stable
class, one can take a smooth even J supported in a fixed annulus and
lying below lambda|w|^(-1-sigma). Independent thinning marks this
channel without changing any original path. Its count N has
predictable compensator q dt in the enlarged filtration.

Suppose, additionally, that ONE Borel finite function b satisfies

    V_t=b(t,X_t) for dt times P-almost every (t,path).       (RJG1.1)

No spatial density, moment bound, Markov property or regularity of b
is assumed. This is the whole-law graph premise, not a restriction
of a PDE to one singular component.

Fix a launch interval I=[a,c] contained in (0,T), with m=c-a>0.
For 0<epsilon<T-c, define the finite phase measure

    M_epsilon(F)
      =1/(q epsilon) E sum_(tau in marked jumps intersect I)
                           integral_0^epsilon
                             F(tau+r,X_(tau+r),V_(tau+r)) dr.
                                                               (RJG1.2)

Its total mass is exactly m. Write its spacetime projection as
M_epsilon^x and the original spacetime occupation as

    mu(dt,dx)=dt Law(X_t)(dx),       mu(total)=T.

Then M_epsilon^x=r_epsilon mu, where a jointly defined density is
the conditional recent-jump count

    r_epsilon(t,x)
       = E[N((t-epsilon,t] intersect I) | X_t=x]/(q epsilon).
                                                               (RJG1.3)

Conditional expectation in (RJG1.3) is understood on the finite
measure space dt times P; the Radon--Nikodym definition is sufficient
and avoids choices of conditional laws at exceptional times.

## RJG2. Weak limits preserve the receiver, not the velocity graph

For every bounded continuous phase test F, right continuity at each
of the finitely many marked times gives

    M_epsilon(F) -> R_I(F)/q,
    R_I(F)=E integral_I dt integral J(w)
                         F(t,X_t,V_(t-)+w) dw.               (RJG2.1)

The bounded summand is dominated by a constant times N(I), which has
finite expectation qm. Thus dominated convergence justifies the
pathwise short-time average limit before compensation is applied.
No future conditioning of the compensator occurs.

Since X has no jumps, spatial projection of (RJG2.1) gives

    M_epsilon^x converges narrowly to 1_I mu.                (RJG2.2)

In contrast, R_I gives zero mass to EVERY Borel velocity graph
{(t,x,u):u=f(t,x)}. For each fixed incoming state and time, the mark
density assigns zero mass to the single value w=f(t,x)-V_(t-).
This fact does not require ordinary spatial absolute continuity.

The graph hypothesis implies M_epsilon is carried by
G_b={(t,x,v):v=b(t,x)}. Indeed (RJG1.1) holds for almost every
time on almost every original path, and restricting to any of the
finitely many postjump intervals preserves that null-time assertion.

## RJG3. Lusin compacts force complete posterior concentration

Let K be any compact spacetime set on which b is continuous. Then b
is bounded on K and its graph G_K is compact in phase spacetime.
The graph support of M_epsilon and Portmanteau applied to (RJG2.1)
give

    limsup M_epsilon^x(K)
      =limsup M_epsilon(G_K)
      <= R_I(G_K)/q=0.                                    (RJG3.1)

By Lusin's theorem for the finite Radon measure mu, for every delta>0
there is such a compact K with mu(K^c)<delta. For every alpha>0,

    mu{r_epsilon>alpha}
       <= mu(K^c)+M_epsilon^x(K)/alpha.

First send epsilon to zero, then delta to zero. Consequently

    r_epsilon -> 0 in mu-measure.                          (RJG3.2)

This is compatible with integral r_epsilon dmu=m: essentially all
postjump mass concentrates on sets with vanishing mu measure. It
cannot be replaced by uniform integrability or by an ordinary
backward jump-rate bound conditional on current position.

In particular,

    ||r_epsilon-1_I||_(L1(mu)) -> 2m,                      (RJG3.3)

because the integral of min(r_epsilon,1_I) tends to zero by bounded
convergence in measure. Thus (RJG2.2) is narrow convergence with
asymptotically maximal total-variation separation from its limit.

For every p>1,

    integral r_epsilon^p dmu -> infinity.                  (RJG3.4)

To see this, for each fixed L the mass of r_epsilon on {r_epsilon<=L}
tends to zero, by bounded convergence in measure. On its complement,
r_epsilon^p>=L^(p-1)r_epsilon. Let epsilon tend to zero and then L
tend to infinity.

## RJG4. Relative entropy diverges, with an exact elementary upper bound

Normalize P_epsilon=M_epsilon^x/m and P_ref=mu/T. Then

    H(P_epsilon|P_ref)
       =(1/m) integral r_epsilon log r_epsilon dmu+log(T/m)
       -> infinity.                                      (RJG4.1)

Indeed the mass below every fixed density cutoff tends to zero,
while r log r on the complementary set is at least r log L; the
negative part is bounded by 1/e and tends to zero in measure.

This entropy is still finite for each epsilon. There is no need to
invoke a Poisson independence assertion. Put
ell(t)=Leb((t-epsilon,t] intersect I), so ell<=epsilon and
integral ell(t)dt=epsilon m. A counting process with compensator q dt
has, on each deterministic interval of length ell,

    E N=q ell,
    E[N(N-1)]=q^2 ell^2.

The second identity follows directly by compensation of
N(N-1)=2 integral N_- dN. Since n log n<=n(n-1) for integers n>=1,
conditional Jensen applied to r_epsilon=E[N/(q epsilon)|t,X_t]
gives, for q epsilon<1,

    integral r_epsilon log r_epsilon dmu
       <= m log(1/(q epsilon))+q epsilon m.

Therefore

    H(P_epsilon|P_ref)
       <= log(T/(m q epsilon))+q epsilon.                 (RJG4.2)

The same count identities give

    integral r_epsilon^2 dmu <= m/(q epsilon)+m.           (RJG4.3)

The theorem asserts divergence without a lower rate. It does not
contradict these logarithmic entropy and inverse-epsilon L2 budgets.

## RJG5. Relation to the actual source bottleneck

This establishes a necessary, source-sensitive behavior of any whole
Borel velocity graph: the postjump occupation of every fixed diffuse
jump channel concentrates on rare present-position states, in the
precise concentration sense (RJG3.2). It remains conceivable for a
very irregular graph to encode this information on ever smaller
occupation subsets. The finite-branching BEL mechanism illustrates
analogous concentration near its outgoing layer; its channel stops
after one jump and does not satisfy the persistent fixed-rate premise
used for the exact normalization above.

A sufficient extra premise for graph exclusion is now exact:
uniform integrability of r_epsilon in L1(mu), even along one sequence
epsilon->0 for one nonzero diffuse original channel, contradicts
(RJG3.2) and its fixed positive total mass. A bound
sup_epsilon integral r_epsilon log_+ r_epsilon dmu<infinity
would suffice. No such bound has been derived from stable comparability.

The binary spatial-label premise I=chi(t,X) does not determine V and
does not give the graph support used in RJG3. Hence this theorem is
not by itself a resolution of the saved label problem. Nor may it be
applied to only the monokinetic singular part of a law without a new
argument showing that the relevant postjump occupation stays there.

The coefficient assumptions enter only to furnish the original
diffuse finite channel. The theorem uses actual right-continuous
postjump paths and their compensator throughout; it is not an
abstract two-moment countertest or a modified-law reset argument.
