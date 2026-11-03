# Independent audit of all-order compact-observation transport

Date: 3 November 2026. Auditor: `/root/copy_current`.
Source: `entropy_all_order_local_observer_transport.md`, frozen blob
`f61746e2cca023624e3abe92b6c7910f977de898`.
Verdict: **NO_GAP_FOUND** in AOT1--5 in the explicitly stated scope.
This receipt is an independent reconstruction, not a target-closure claim.

## Reconstruction

1. Conditional on the hidden state, the two product-observer noises are
   independent. A fixed observed velocity cutoff therefore inserts the
   deterministic likelihood weight
   `a_L(v)=E zeta_L(v+N_c)` into the hidden law without changing any
   physical row or conditioning its dynamics. The isotropic stable
   density bound gives `a_L(v)<=C c L^d |v|^(-d-sigma)` above the stated
   fixed radius. Multiplying this by VCW's actual time-collapsed hidden
   velocity tail after ONE fixed spatial convolution gives
   `nu_h{|V|>R}<=C_(Q,L)R^(-d-1-2sigma)`. Thus `q_*=d+1+2sigma>2`
   for every allowed dimension and order. This is a tail of the hidden
   V under a finite observation weight, not a false high moment of Z.

2. The weak-tail interpolation follows by splitting at H: for
   `0<=F<=4`, `m=integral F dnu_h`, the low part is `H^2m` and the high
   part is `C H^(2-q_*)`. Optimizing yields
   `integral |V|^2F dnu_h<=C m^(1-2/q_*)`. Constants absorb the bounded
   m range. This uses no strong critical moment.

3. Retaining the same Z in the fine and coarse spatial channels makes
   the half-amplitude debit exactly
   `e(t,h)=r(t,h)-r(t,2^(-1/sigma)h)>=0`. Its logarithmic band integral
   telescopes at the SAME hidden law; it is not a changing-shear debit.
   The global risk supplied by MCT (or the one fixed FCT residual law)
   is the one used in the interpolation and telescope. No monotonicity
   of cutoff risk is asserted or needed.

4. In the passive transport variation the score can be put on the
   second spatial noise, with absolute value at most `C|V|/h`.
   Subtracting the fine perspective with its fine spatial cutoff gives
   AOT8 exactly. The velocity cutoff is already part of the fine
   observation and is untouched by this spatial transport variation.
   This does not remove velocity-cutoff terms from other row currents.

5. The spatial-cutoff remainder is integrated in its signed second-
   noise score before taking absolute values. It is bounded by
   `C Q^(-1)E[|V|zeta_L(V+N_c)]`. The stable likelihood gives
   `sup_v |v|a_L(v)<infinity`, since `d+sigma>1`; hence the bound is
   pointwise in physical time and works also at `sigma<=1`. There is
   no hidden use of an unconditional first velocity moment.

6. Conditional on `(Y_f,Z,N')`, the residual `I-A` has mean zero.
   The output weight `chi_Q(Y_h)zeta_L(Z)` is measurable there, so the
   exact weighted identity is
   `E weight(2I-b-A)^2=4E weight(I-b)^2-3E weight(A-b)^2`.
   Cauchy--Schwarz with |V| on the SECOND residual, followed by the
   weak-tail interpolation, proves the time-integrated main bound
   `C_(Q,L)h^(-1)rbar^a_* ebar^(1/2)`. Its first factor is bounded by
   the global debit and its second weighted residual mass by global
   risk. All conditioning and weights used in this step are legal.

7. On a logarithmic block `[A,2A]`, monotonicity and the genuine debit
   telescope give `A^(1/2)rbar(A)^(a_*+1/2)`. With
   `b_*=a_*+1/2=1-1/q_*`, inserting MCT gives
   `C A^(-a_*)ell(A)^b_*`; FCT omits ell. Dyadic summation converges
   because `a_*>0`. The cutoff remainder integrates to `C exp(-S)`.
   Every polynomial lower horizon lies inside the sharp logarithmic
   source window for sufficiently small alpha, as stated.

## Scope retained

The physical law is un-killed and retains its actual full row. The
observation cutoffs Q,L are fixed; constants need not remain bounded as
L tends to infinity. The result controls only the named frozen passive
transport variation on the microscopic window. All other information
currents, observation-cutoff terms, and genuine time faces remain in a
full identity. It does not determine ARE's macroscopic mixed-current
sign or establish the unrestricted Holder estimate.

Supporting interfaces previously reconstructed by this auditor include
VCW1--7 (`copy_audit_weak_critical_streaming_tail.md`), ULT's weighted
half-noise subtraction (`copy_audit_unkilled_local_product_transport.md`),
and the original full-observer MCT/FCT source traces. AOT's only density
estimate is for its independent isotropic stable observation kernel.
