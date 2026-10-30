# Independent audit of the universal bridge flux score

Date: 2026-10-30. Author: `/root/bridge_intrinsic_energy`.
Audited source: [UFS](clock_universal_bridge_flux_score.md), Git blob
`5f53bf5cf2693b6af3403aac5317655682e12dc7`.
Result: **NO GAP FOUND in the exact single-bridge, mixture, observed-score
and entropy identities, with their explicitly retained integrability scope.**

## AUF1. Pushforward and scale factors

For `y=F(x)`, `J=DF` and `p_F(F(x))=p_B(x)/det J`, the row-wise Piola
formula applied to `C=J J^T` gives

    [div_y(C p_F)]_i(F(x))
      =(det J)^(-1) sum_k partial_(x_k)(J_(ik) p_B).

After division by p_F this is `J grad log p_B+Delta F`.
For the symmetric GTC Jacobian C is J^2. Inserting
`grad log p_B=-x/u+b` and `F=x+(1-u)b` gives exactly

    R=b/u+(J-I)b-(J-I)x/u+Delta F.

For `Y=sqrt(Q)F`, the covariance per operational time is
`(Q/q)J^2`. The divergence scales by `Q^(-1/2)`, so its combined score
is `-Y/(q u)+(sqrt(Q)/q)R`. This verifies the universal coefficient of
Y: there is no leftover factor Q/q in that linear term.

## AUF2. Remainder energy

The BIE drift-energy, critical endpoint and gradient identities pay b,
J-I and grad J on `[eta,1)`. For the only extra factor x, Gaussian
integration by parts gives, first with compact cutoffs,

    int x_i^2 a^2 g_u
       =u int a^2 g_u+2u int x_i a partial_i a g_u
       <=u int a^2 g_u+(1/2)int x_i^2 a^2 g_u
                              +2u^2 int |partial_i a|^2g_u.

Rearrangement is the inequality used in UFS2. Apply it to every matrix
entry, sum derivative coordinates and use the bounded density ratio
`p_B/g_u`. This gives the stated integrated R square bounded by
`C_eta Ent`, with no terminal logarithmic divergence. For a constant
endpoint tilt each summand in R vanishes identically.

Actual scaling gives `q int |e|^2 p = (Q/q) int |R|^2 p_B`.
Thus both the q factor and the entropy dependence in UFS6 are correct.

## AUF3. Mixtures and full Gaussian observation

At a fixed mark q, the distribution of frozen prehistory is independent
of the current bridge fraction. Therefore conditional integration of
the component identity is valid in the distributional velocity sense.
Jensen gives the square-integrable error density with weight rho^-1.
The current `D=int(v-v_pre)p_component` has global L1 bound C sqrt(q),
so it remains meaningful when the original velocity has no first moment.
The two terms `v rho` and `Pi_pre` must not be integrated globally
separately without additional moment assumptions.

Convolution with an independent full Gaussian of ACTUAL covariance S
preserves the distributional identity and decreases the error energy.
The elementary Gaussian identity

    (v_current mu)*G_S
          =v m+S_(v,x)grad_x m+S_(v,v)grad_v m

proves UFS10, including both plus signs. Correlation of the observation
noise therefore produces the displayed mixed spatial score and does not
remove the incoming-velocity posterior.

## AUF4. Power identity and outstanding terms

With `S'(u)=-theta q diag(0,I)`, the actual bridge covariance q C and the
observation derivative give

    partial_u m=(q/2)div_v[div_v Q_C-theta grad_v m].

Testing by `p m^(p-1)` gives UFS12 after UFS9 is inserted. In the first
term, `int m^(p-2)grad m . v m=-(d/p)int m^p`; this is exactly the
coefficient `-d(p-1)/(2u)` in UFS13. The factor q multiplying the error
and the positive observation-Fisher term both remain necessary.

These integrations are justified on the finite positive-covariance
rectangles and with the cutoffs specified in UFS. Their unweighted
error estimate does not itself pay the additional factor m^(p-1) in a
power integral. Nor is a uniform bound asserted for the incoming
posterior term, the mixed score, or the sum over infinitely many clock
atoms. All those limitations are correctly retained in UFS7.

The identity is useful because a row-dependent scalar Gaussian variance
has disappeared from the linear combined score. It is not a proof that
its incoming posterior is an arbitrary fixed or Gaussian label under
the actual evolving law. Any subsequent closure must keep that evolution
and the endpoint terms of the bridge intervals.
