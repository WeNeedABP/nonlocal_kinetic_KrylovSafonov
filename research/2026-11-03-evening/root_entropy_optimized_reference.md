# An entropy-optimized additive reference and its exact excess-curvature gate

Date: 3 November 2026. Author: /root.
Status: complete auxiliary candidate; independent reconstruction requested.
Abbreviation: EOR. No unrestricted regularity conclusion is claimed.

BOR constructs an additive reference using original-law curvature. This
note applies the same backward construction directly to CEP's entropy
weighted curvature. It keeps CEP's positive receiving heat. The remaining
sufficient condition is an upper bound for curvature MINUS that heat;
it does not require every positive curvature charge to vanish.

## EOR1. Data and the exact potential

Use BOR1's two actual laws, compact initial phases, one common continuous
clipped color c, and the MRP conditional mean/source/jump-energy bounds.
Take the COMMON terminal test F=c(1,.), with its structural global kinetic
C^alpha modulus. Assume
0<alpha<=alpha_0<min(1,sigma/2), 0<sigma<2.
Let E=(E_0+E_1)/2 be the balanced original mixture, retaining the immutable
bit I. The actual predictable row k may read the full history.

For 0<delta<1/4 use precisely CEP's potential

    Phi_delta(c,u)
       =-c log((u+delta)/(1+2delta))
          -(1-c)log((1-u+delta)/(1+2delta)),
    Phi_u(c,u)=(1-c)/(1-u+delta)-c/(u+delta).          (EOR1)

For an additive deterministic even row a(t,w) in [lambda,Lambda],
let u=u^a be its backward continuation of F. Define the ACTUAL
receiving heat

    H_delta(a)=E integral_0^1 integral
        [Phi_delta(c,u+Delta_w u)-Phi_delta(c,u)
                              -Phi_u(c,u)Delta_w u]k nu dt >=0.    (EOR2)

Here c is the pre-jump color. The source state and original history
are retained throughout. For each fixed alpha,delta the heat is finite:
it is bounded by C delta^(-2) times the original-law u energy, and BOR2
gives the latter finite integral uniformly over all additive rows.

## EOR2. Construct the reference backward

For a candidate a put

    g^a(t,omega,w)
          =Phi_u(c(t,Z_(t-)),u^a(t,Z_(t-)))
                                delta_w^2 u^a(t,Z_(t-)),
    A^a(t,w)=E g^a(t,omega,w).                       (EOR3)

There exists a deterministic additive a with

    a=lambda when A^a>0,
    a=Lambda when A^a<0.                             (EOR4)

This is the MINIMIZING sign, opposite to BOR's upper-defect selection.

The proof is the backward grid construction of BOR3. On [t_j,t_(j+1)),
form g_n using the already constructed u_n(t_(j+1),.), the actual c(t_j,.)
and actual marginal law at t_j; choose lambda for its positive mean and
Lambda for its negative mean, with any fixed value at zero. The value at
each nonzero mark w is finite even on the last interval, where the terminal
F need not have a stable generator. No mark integral of this unsmoothed
last-step selector is used in constructing the bounded measurable row.

Pass weak-star in dt(1 wedge |w|^2)nu(dw). The additive future exponents
identify u_n -> u^a locally uniformly on compact preterminal strips.
The map Phi_u is bounded and Lipschitz on [0,1]^2 at each fixed delta.
Consequently, on every compact preterminal time/mark set, the delayed
A_n converge strongly in L1 to A^a, using continuity of c and narrow
continuity/tightness of the actual marginals as in BOR. For every
b(t,w) in [lambda,Lambda], the discrete inequality is now

    (a_n-b)A_n<=0.

Passing to the limit and choosing b=lambda,Lambda proves EOR4.
Evenness is preserved because the centered second response is even in w.
The resulting a is deterministic after construction; it does not read a
random actual state or use a future-conditioned compensator.

For each FIXED alpha,delta, the limiting full response is integrable:

    integral_0^1 integral |A^a(t,w)|nu(dw)dt
      <= C delta^(-1) integral_0^1 h^(-1+alpha/sigma)dh
      <= C/(alpha delta).                           (EOR5)

The same bound holds for E|g^a|. Thus the compact time/mark exhaustion
is legal. No endpoint uniformity in alpha or delta is assumed in the
existence argument. BOR2 supplies all test and original Dynkin estimates
uniformly over the constructed reference class.

## EOR3. A smaller-Jordan-mass bound for the entropy coefficient work

For the selected a define nonnegative ORIGINAL-source quantities

    P_delta(t,w)=E(g^a(t,omega,w))_+,
    N_delta(t,w)=E(g^a(t,omega,w))_-,
    A^a=P_delta-N_delta,
    B^a(t,w)=E[k(t,omega,w)g^a(t,omega,w)].            (EOR6)

The expectations include the label and hidden history; no common state
version of k is assumed. Ellipticity gives

    B^a>=lambda P_delta-Lambda N_delta.

By EOR4, a A^a is the minimum over a in [lambda,Lambda]. Therefore

    -B^a+a A^a <=(Lambda-lambda)min(P_delta,N_delta). (EOR7)

If A>=0 this reads (Lambda-lambda)N; if A<0 it reads
(Lambda-lambda)P. At A=0 the same formula holds for every a.

Evenness of each actual row now yields the exact coefficient work

    S_delta(a):=-E integral_0^1
                     Phi_u(c,u)(L_k-L_a)u dt
      = (1/2)integral_0^1 integral[-B^a+a A^a]nu dt.

Thus

    S_delta(a)<=(Lambda-lambda)/2
                   integral integral min(P_delta,N_delta)nu dt.   (EOR8)

This estimate is in original occupation and has not discarded the heat.

## EOR4. Combine with the full CEP ledger

ERC's mixed response estimate is uniform over the chosen additive rows,
as BOR2 shows by splitting off their common isotropic baseline. Set

    kappa_alpha=(alpha log(e/alpha))^((2-sigma)/4).

CEP's two-variable jump formula consequently gives

    |S_delta(a)-I_delta(a)-H_delta(a)|
        <=C{alpha log(e/alpha)+alpha log(e/delta)
                                    +delta+kappa_alpha/delta},   (EOR9)
    I_delta(a)=E Phi_delta(I,u^a(0,Z_0)).

The full jump remainder is the nonnegative u-Bregman term at the PRE-color
plus Delta c[Phi_c(u')-Phi_c(u)]. The latter is bounded in absolute value
by C delta^(-1)|Delta c Delta u| and paid by ERC. The continuous BV source
costs C alpha log(e/delta). The possible continuous martingale part of c
does not add a second-order term: Phi_cc=0 and u has no continuous
martingale part. The terminal self-entropy is paid by the two conditional
wrong-color means. These are exactly CEP's admissibility and sign
conventions; no terminal or true-source term is redefined.

BOR5's uniform endpoint component gives, for the SAME selected a,

    I_delta(a)>=m_*/[2(1+2delta)].                    (EOR10)

Combining EOR8--10 proves the exact all-order gate

    m_*/[2(1+2delta)]
      <= J_delta(a)-H_delta(a)
          +C{alpha log(e/alpha)+alpha log(e/delta)
                                    +delta+kappa_alpha/delta},
    J_delta(a)=(Lambda-lambda)/2
                      integral integral min(P_delta,N_delta)nu dt. (EOR11)

Choose delta=sqrt(kappa_alpha). The error tends to zero for EVERY
0<sigma<2, at rate C(alpha log(e/alpha))^((2-sigma)/8).
A normalized sharp-failure sequence must consequently satisfy

    liminf_[alpha->0] [J_delta(a)-H_delta(a)] >= m_*/2.        (EOR12)

Equivalently, a proof that the limsup of this selected excess is at most
zero would resolve the normalized contradiction. This is strictly less
demanding as a sufficient condition than J_delta(a)->0: the retained
positive receiving heat is allowed to pay a nonvanishing curvature mass.
It is NOT claimed that either sufficient condition follows from the
present hypotheses.

## EOR5. Spatial terminal readouts and limitations

PLT permits the same construction with a common spatial terminal test
F different from c(1,.). The full CEP chain rule then has the actual
terminal term Phi_delta(c_1,F(X_1)), or a buffered terminal time after a
fixed rescaling. Its Bayes log-loss bound, positive alive-weight lower
bound, genuine death probability, and fixed-stop limit order must be
inserted verbatim. The selector and the coefficient-work algebra are
unchanged. No alpha-uniform growing-stop estimate is asserted.

The new item is the constructed entropy-optimized reference and the
heat-retaining ORIGINAL-occupation excess in EOR11. It is not a density
estimate or an occupation transfer. The original coefficient can vary
arbitrarily over marks and history. Bounding the excess requires the
full normalized common-profile geometry; a small bracket alone does not
make its absolute curvature terms small. No sign is assigned to an
omitted heat, and no unrestricted target conclusion is claimed.

Exact dependencies:
- BOR, root_backward_original_law_reference.md,
  cd1e99a4e8b648b3cf5dd735635c72c5d169aec9; independent audit
  defect_audit_backward_original_reference.md,
  1cdbbb6a103b5b81053d7b33a823bc40282dbdff.
- CEP, defect_cross_entropy_pair_potential_ledger.md,
  6cdc1da696c7e1255299dbc16a53c3d732803227.
- ERC, defect_entropy_reference_covariation.md,
  3c65c685dbe01af88bb7e1f2a88f34154569e7af.
- PLT, defect_posterior_log_loss_terminal_bridge.md,
  d378a347f10ea03729184faabd2d9c956a8f7633.

