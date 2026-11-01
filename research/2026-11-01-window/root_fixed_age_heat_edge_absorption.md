# Fixed-age caps remove a separate finite-scale amplitude comparison

Date: 2026-11-01. Author: `/root`.
Status: abstract limiting lemma for a COMPLETE heat rectangle. It does
not supply the missing rectangle, its coefficient faces, or a current
estimate. In particular it gives no new range of the target theorem.

## FEA1. Exact hypotheses

Fix the cohort age h>0 BEFORE taking the auxiliary fine scale to zero.
Let I be a bounded physical-time interval and Theta a finite positive
measure parameter space of mass w. Suppose nonnegative fine entropies
F_h(s,r,theta) and a nonnegative potential V_h(s,r) satisfy:

1. For almost every s,theta, F_h(s,r,theta) tends to D_h(s) as r->0.
2. F_h and V_h are bounded by an integrable function C_h(s), allowed
   to depend on h, uniformly in the displayed r,theta.
3. V_h(s,r) tends to V_h(s,0), and V_h(s,0)<=A D_h(s)+B_h(s),
   where B_h is integrable. The potential need not be monotone in r.
4. The COMPLETE actual rectangle, with all sources and physical edges
   already paid, gives for every epsilon>0

   E_h(epsilon) <= I_h(epsilon)+c integral_I integral_epsilon^R(s)
                  [V_h(s,r)-V_h(s,k r)] dr/r ds,

   where k>1 is fixed, E_h(epsilon)=integral_I integral_Theta
   F_h(s,epsilon,theta)dtheta ds, and limsup I_h(epsilon)<=J_h.
   If R(s)<epsilon, the domain is restricted to R(s)>=epsilon;
   assume R(s)>0 almost everywhere and use its actual retained edges.

All integrals and bounds concern the SAME actual priors and the same
source/label convention. No replacement by a frozen independent law is
part of these hypotheses.

## FEA2. Limit and absorption

The exact change of variables u=k r gives

 integral_epsilon^R [V(r)-V(k r)]dr/r
   =integral_epsilon^(k epsilon) V(r)dr/r
                          -integral_R^(k R) V(r)dr/r.

The second term is nonpositive because V>=0. In the first put r=epsilon u
and use dominated convergence on I times [1,k]. It converges to
log(k) integral_I V_h(s,0)ds. The moving restriction R(s)>=epsilon
has the same limit by domination. Independently, the fine entropy
converges to w integral_I D_h(s)ds. Therefore

 [w-c A log(k)] integral_I D_h
                    <=J_h+c log(k) integral_I B_h.            (FEA1)

If c A log(k)<w, this absorbs with no comparison between different
positive covariance amplitudes at a fixed nonzero epsilon. The only
needed fine-edge information is their common fixed-h limit. Neither
monotonicity of V nor monotonicity of F in r was used in this step.

## FEA3. Application interface and limitations

For the actual old/recent pair nu_h<=mu/h with bounded masses,
the regularized logarithmic perspective and every fixed relative power
have a finite fixed-h bound, preserved by common observation. FCL
(`stable_diagnostic_future_clock_entropy_limit.md`) proves that the
future-only clock/Gaussian observation has the same physical rational
entropy limit for each fixed positive amplitude. Positive base blur
can be removed in FCL's stated ordered manner. For a bounded
coefficient potential whose observed coefficient also converges, the
same cap supplies the domination needed above; convergence of that
coefficient must be checked, not inferred from entropy convergence alone.

Thus the finite-epsilon relative-power amplitude counterexample GAE
does not by itself rule out a rectangle argument that first takes
epsilon->0 at each fixed h. GLA/CLA remain useful quantitative tools,
but their multiplicative amplitude factor is not mandatory in FEA1.
Consequently HAT's scalar threshold is a calibration for that particular
finite-amplitude estimator, not a universal obstruction to this limit.

This observation DOES NOT repair OCL's different signed covariance
faces: hypothesis4 requires the difference of ONE actual potential
at r and k r. Separate upper/lower bounds by D_h/r have no such
telescope and cannot be substituted. Nor does FEA1 give an h-uniform
bound unless J_h and B_h have actually paid h dependence. A raw-power
mass baseline divided by p-1 is retained; choosing p=p(h)->1 does not
make that baseline disappear. Source, terminal, and current derivative
limits are not justified merely by the entropy-value limit used here.
