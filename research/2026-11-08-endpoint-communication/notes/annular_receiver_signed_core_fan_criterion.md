# Annular receiver coverage reduces the fan to a signed original core primitive

Date: 2026-11-09. Author: /root/paired_trace.
Abbreviation: ARSC. Status: **WRITTEN SIGNED NECESSARY DEBIT AND CONDITIONAL COMMUNICATION CRITERION; independent audit requested.**

The exact target remains unresolved. TAS disproves a general absolute-curvature bound on a straight receiver fan. This note removes that false obligation: receivers separated from both incoming velocities need only an annular positive-curvature budget, and the original source pays that budget up to a SIGNED small-core collision primitive. The signed primitive remains unpaid for general native profiles.

Essential sources are handled by spatially mollified initial fibers. All source integration then occurs against an absolutely continuous phase measure; no rough row is evaluated on an exceptional zero-volume fan. The constants do not depend on the mollifier width, which may tend to zero after each classical field has been fixed.

## 1. Original fields, source measure and fixed geometry

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda, 0<T_0<T, and Delta=T-T_0. Let the nonnegative classical original profiles h_i, i=0,1, have full even rows k_i with lambda<=k_i<=Lambda and

    (T_v+L_(k_i))h_i<=S almost everywhere,
    T_v=partial_t+v dot grad_x,          S>=0.         (ARSC1)

The full original principal values exist. Nonnegativity holds on every receiving tail at the required physical sources.

Let |x_i|<=M_0. Choose fixed positive radii delta_*,J,V,r,rho,R such that

    V>(J+M_0+delta_*)/T_0,
    R>V+r,
    m_(r,rho):=|B_r|-2|B_rho|>0.                     (ARSC2)

The source domain contains all positions x_i+y+t v with |y|<=delta_*, |v|<=V and 0<=t<=T, with an open margin. Its source velocities contain the closed B_V, and its classical receiving region contains the fixed B_(V+R). All these radii and regions are chosen before a native index.

For each i choose a nonnegative smooth probability density eta_i(y), supported in B_(delta_*). It may have a much smaller support; no derivative or sup-norm bound for eta_i enters the constants below. Assume

    H_i^0:=int eta_i(y)int_(B_V)h_i(0,x_i+y,v)dv dy
           <=H_seed,i.                               (ARSC3)

The fan source measure is

    eta_i(x-x_i-t v) dx 1_(B_V)(v)dv dt.

The transformation (t,y,v)->(t,x_i+y+t v,v) has Jacobian one. Therefore the essential original source inequality can be integrated against this measure without assigning exceptional row values to a prescribed path.

## 2. Keep the original signed core and only the useful annulus

Define the original small-core collision

    C_(i,rho)(t,x,v)
      =(1/2)int_(0<|w|<=rho)delta_w^2 h_i(t,x,v)
                           k_i(t,x,v,w)nu(dw),
    nu(dw)=|w|^(-d-sigma)dw,                           (ARSC4)

and the unweighted positive annulus

    P_(i,rho,R)=int_(rho<|w|<=R)(delta_w^2 h_i)_+nu(dw).

The full negative tail outside rho is bounded by positivity:

    (delta_w^2 h_i)_-<=2h_i(t,x,v).

Thus, with beta_rho=Lambda |S^(d-1)|rho^(-sigma)/sigma,

    L_(k_i)h_i
       >=C_(i,rho)+(lambda/2)P_(i,rho,R)-beta_rho h_i.

The full positive tail outside R is discarded with its favorable sign. Neither the original core row nor a receiver is replaced. Combining with ARSC1 gives almost everywhere

    (T_v-beta_rho)h_i+(lambda/2)P_(i,rho,R)
                              <=S-C_(i,rho).          (ARSC5)

Unlike BFD, this estimate does not split the small-core collision into separately charged positive and negative parts.

## 3. The exact signed primitive criterion

Set

    H_i(t)=int eta_i(y)int_(B_V)
                    h_i(t,x_i+y+t v,v)dv dy,

    K_i(t)=int_0^t exp(-beta_rho s)
       int eta_i(y)int_(B_V)
            C_(i,rho)(s,x_i+y+s v,v)dv dy ds.          (ARSC6)

At each fixed classical field, the finite-radius collision is integrable on the required compact, even though its bound need not be uniform in the native index. Multiplying ARSC5 by exp(-beta_rho t), using the genuine ballistic derivative and integrating the absolutely continuous source measure gives

    exp(-beta_rho t)H_i(t)
      +(lambda/2)int_0^t exp(-beta_rho s)
        int eta_i(y)int_(B_V)
              P_(i,rho,R)(s,x_i+y+s v,v)dv dy ds
    <=H_i^0+S|B_V|int_0^t exp(-beta_rho s)ds-K_i(t).   (ARSC7)

Suppose

    K_i(t)>=-B_i       for every 0<=t<=T,             (ARSC8)

with B_i finite. This is a lower bound on a SIGNED weighted prefix integral. It is weaker than a bound on the integral of the absolute core collision or on either absolute curvature sign.

Writing A_i=H_i^0+S T|B_V|+B_i, nonnegativity and ARSC7 imply

    sup_t H_i(t)<=exp(beta_rho T)A_i,                 (ARSC9)

    int_0^T int eta_i(y)int_(B_V)
       P_(i,rho,R)(t,x_i+y+t v,v)dv dy dt
                     <=(2/lambda)exp(beta_rho T)A_i.  (ARSC10)

A bound only at t=T would pay ARSC10 but would not by itself give the uniform intermediate height bound ARSC9. The prefix condition in ARSC8 is retained for that reason.

## 4. The common receiver set avoids both cores

Let E=(T_0,T) x B_J. For (t,x) in E and y_i in the respective support, define

    v_i=(x-x_i-y_i)/t in B_V.

For each pair (y_0,y_1) take the common receiver set

    U(t,x,y_0,y_1)=B_r \ [B_rho(v_0) union B_rho(v_1)].

It has measure at least m_(r,rho)>0. For u in U, both increments u-v_i lie in the annulus (rho,R). Nonnegativity of the reflected receiver gives

    int_U h_i(t,x,u)du
       <=R^(d+sigma)P_(i,rho,R)(t,x,v_i)
                              +2|B_r|h_i(t,x,v_i).    (ARSC11)

Assume the original pair obeys

    h_0(t,x,u)+h_1(t,x,u)>=alpha^(-1) on E x B_r.      (ARSC12)

Integrate this inequality over U, then average independently in y_0,y_1 with eta_0 eta_1, and finally integrate over E. The two terms on the right of ARSC11 depend only on their own y_i. For each such y_i the change x=x_i+y_i+t v has Jacobian t^d<=T^d. Equations ARSC9--10 therefore yield

    Delta |B_J| m_(r,rho) /alpha
       <=C_ARSC [H_0^0+H_1^0+2S T |B_V|+B_0+B_1],

    C_ARSC=T^d exp(beta_rho T)
               [2R^(d+sigma)/lambda+2|B_r|Delta].     (ARSC13)

This is a finite-locus contradiction if the signed deficits B_i stay uniformly bounded. More generally, define

    B_i=(-inf_(0<=t<=T)K_i(t))_+.

Then ARSC13 is the necessary SIGNED debit

    B_0+B_1
       >=[Delta |B_J|m_(r,rho)/C_ARSC]alpha^(-1)
           -H_0^0-H_1^0-2S T|B_V|.                  (ARSC14)

Every fixed sufficiently small rho has its own displayed constants. No rho-to-zero limit is taken before the native index, and the exponential rho-dependence is not suppressed.

## 5. The one-fiber seed and the essential-source order

Suppose the existing actual seed is only

    int_(B_V)h_i(0,x_i,v)dv<=H_seed,i.

At each fixed classical field, the receiving mean is continuous in x on a neighborhood of x_i. One can choose a smooth probability mollifier eta_i supported in a sufficiently small ball, at most delta_*, so that ARSC3 is at most H_seed,i+1. Its support can also be required to have radius at most 1/n at native index n.

This operation uses actual finite-index continuity; it does not assert a uniform spatial seed neighborhood. ARSC's constants are independent of that chosen width. Its signed primitive premise, however, must hold for the SAME chosen mollified fan. A signed bound on a zero-volume fan cannot be passed to these measures by an unsupported trace argument, and a bound that depends on negative powers of the mollifier width does not close the criterion.

Thus the legitimate order is: fixed source/receiver geometry and rho; each classical field and its actual initial receiving seed; a sufficiently narrow initial mollifier; the full original essential-source integration; a UNIFORM bound on the signed primitives if one can prove it; only then the native limit.

## 6. SCC and TAS retain their cancellation

For the SCC/TAS profiles, the original full collision vanishes at every source, and the global profile height is bounded by one fixed M_*. Hence

    C_rho=-L_(|w|>rho)h,
    |C_rho|<=C_(d,sigma,Lambda)M_*rho^(-sigma).         (ARSC15)

This bound is uniform in the saddle regularization parameter and in the mollifier width. Therefore the signed primitive condition ARSC8 is paid for these examples. Their diverging positive and negative small-core curvatures are not separately charged.

In TAS, at the exact central fan x=t v the angular symmetry in fact makes the original signed core itself zero. ARSC15 is the robust statement valid for the spatially mollified fans needed to justify essential sources.

This compatibility is the point of the annular construction. It does not establish ARSC8 for a native complementary family whose global height can be of order alpha^(-1). Using that global height in ARSC15 would give a debit of the very order ARSC14 requires.

## 7. What remains unpaid

ARSC narrows the desired payment from all absolute off-contact curvature to the negative signed primitive of the ORIGINAL small-core collision on a specified absolutely continuous receiver fan. That quantity may include cancellations both across increment directions and across time. No adjoint row was commuted through a receiver difference, and no selected-law receiving budget was transferred to the fan.

The natural next test is to connect K_i to the same native small-core/source-cohort law, or to a signed receiver transport identity that preserves the original row. A generic initial-fiber seed, a bounded ordinary characteristic variation on another law, or an absolute curvature estimate contradicted by TAS does not supply ARSC8.

Exact sources:

- BFD: `ballistic_receiver_fan_negative_curvature_debit.md`, blob `3dd64119a0eeee9748fd4d15459f6ac83d0ea616`.
- SCC: `source_compatible_saddle_curvature_calibration.md`, blob `66e8758d03a4442b815fed069db318a53efeaa0f`.
- TAS: `transport_aligned_saddle_fan_curvature_obstruction.md`, blob `48975e8b05bb4e0d80439146d27d3e27dba9b5bb`.
- SAO: `transport_aligned_saddle_actual_occupation.md`, blob `449fc05319ae611154f029e2078d4925fbb7b1f9`, demonstrates actual proximal communication in that same cancellation-compatible calibration.

No historical source or shared navigation file was modified.
