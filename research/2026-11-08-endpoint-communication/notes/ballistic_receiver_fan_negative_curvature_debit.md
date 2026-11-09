# A finite-radius negative-curvature debit on original ballistic receiver fans

Date: 2026-11-08. Author: /root/paired_trace.
Abbreviation: BFD. Status: **WRITTEN ALL-DIMENSIONAL NECESSARY DEBIT AND CONDITIONAL FINITE-LOCUS CRITERION; independent audit requested.**

The exact target remains unresolved. The result concerns ORIGINAL nonnegative profiles and their original source rows. It shows that complementary native profiles with bounded initial receiving means must accumulate negative velocity curvature on at least one off-contact straight receiver fan. A uniform bound for that fan cost is not proved. In particular, a receiving budget along actual proximal trajectories cannot be assigned to this different fan measure.

Compared with AFC, this criterion permits arbitrary x-dependent velocity curvature, every dimension and every 0<sigma<2. It requires only an upper original source bound. Its remaining assumption for a contradiction is an integrated off-contact negative-curvature bound. AFC gives a stronger pointwise finite-height conclusion in its own specified affine class.

## 1. Fixed geometry, original rows and the exact fan cost

Fix d>=1, 0<sigma<2, 0<lambda<=Lambda and 0<T_0<T. Put Delta=T-T_0. Fix positive radii J,V,r,R and M such that

    V>(J+M)/T_0,             R>V+r.                    (BFD1)

Let x_i in B_M, i=0,1. Let Omega be an open spatial set containing the compact fans

    {x_i+t v: 0<=t<=T, |v|<=V}

with an open margin. The equation is valid on an open source neighborhood of these fans with source velocities in a neighborhood of the closed B_V. All receiving points with |v|<=V+R there belong to a classical receiving region. At fixed fields, assume enough classical regularity that h, T_v h and the finite-radius second-difference integrals below are continuous on these compacts. For example C^1 in (t,x) and C^2 in v locally on the stated receiving region suffice. No regularity of the kernel is assumed.

Each h_i is nonnegative on its ENTIRE velocity receiving domain at these times and positions. Its full original principal value exists, and

    G_i=(partial_t+v dot grad_x+L_{k_i})h_i <= S

holds almost everywhere on the open source region, with fixed S>=0. The row k_i(t,x,v,w) is measurable, even in w and satisfies lambda<=k_i<=Lambda, with

    L_k h=(1/2)int delta_w^2 h(t,x,v)
                         k(t,x,v,w)|w|^(-d-sigma)dw.  (BFD2)

No source-receiver symmetry or relation between the two rows is required for this lemma. The full receiving tails remain in BFD2.

Write nu(dw)=|w|^(-d-sigma)dw, and define at a source point

    P_R[h]=int_(0<|w|<=R) (delta_w^2 h)_+ nu(dw),
    N_R[h]=int_(0<|w|<=R) (delta_w^2 h)_- nu(dw).       (BFD3)

The two straight-fan costs are

    M_i^+ =int_0^T int_(B_V)
           P_R[h_i](t,x_i+t v,v) dv dt,
    M_i^- =int_0^T int_(B_V)
           N_R[h_i](t,x_i+t v,v) dv dt.                (BFD4)

These are unweighted Lebesgue averages over the ORIGINAL receiving-velocity fan. Its source is x_i+t v and its incoming receiver is v; these quantities are not evaluated at a proximal winner unless a separate argument proves that fact.

Assume the one-fiber initial receiving masses

    H_i^0=int_(B_V) h_i(0,x_i,v)dv                     (BFD5)

are finite. No pointwise bound on the initial fiber is needed.

## 2. Positivity pays the whole negative far tail

Let

    c_(d,sigma)=|S^(d-1)|/sigma,
    beta_R=Lambda c_(d,sigma) R^(-sigma).              (BFD6)

For every receiving increment, h>=0 implies

    (delta_w^2 h(t,x,v))_- <=2h(t,x,v).

Consequently the ENTIRE original tail satisfies

    (1/2)int_(|w|>R) delta_w^2 h k nu
       >=-beta_R h(t,x,v).

The positive tail was discarded favorably, not removed from the operator. Combining this with the original ellipticity on the finite receiving ball yields, at almost every source point,

    (T_v-beta_R)h +(lambda/2)P_R[h]
                        <=S+(Lambda/2)N_R[h].         (BFD7)

Every term of BFD7 is continuous on the fixed classical source/receiving compact. Near w=0, a local C^2 bound dominates the second difference by C|w|^2, and sigma<2 makes this integrable; away from zero the integration region is compact. Thus BFD7 extends from the full-measure source set to EVERY interior point by continuity.

This is the source-trace justification for the fan, which has zero ambient phase-volume. No value of the measurable k or of an exceptional source representative was prescribed on that fan. No continuity of an infinite receiving-tail integral is used. The radius R and receiving compact are chosen before a native classical index.

## 3. Ballistic propagation also pays the fan's positive curvature

Set

    H_i(t)=int_(B_V) h_i(t,x_i+t v,v)dv,
    A_i=H_i^0+S T |B_V|+(Lambda/2)M_i^-.              (BFD8)

Along each straight flight, d/dt h_i(t,x_i+t v,v)=T_v h_i. Multiply BFD7 by exp(-beta_R t), integrate in time and v, and use the original nonnegative terminal values. It follows that

    sup_(0<=t<=T) H_i(t) <= exp(beta_R T) A_i,         (BFD9)

and, retaining the nonnegative positive-curvature term,

    M_i^+ <= (2/lambda)exp(beta_R T) A_i.              (BFD10)

For clarity, the exact weighted inequality behind both statements is

    exp(-beta_R t)H_i(t)
      +(lambda/2)int_0^t exp(-beta_R s)
           int_(B_V)P_R[h_i](s,x_i+s v,v)dv ds
    <=H_i^0+S |B_V|int_0^t exp(-beta_R s)ds
      +(Lambda/2)int_0^t exp(-beta_R s)
           int_(B_V)N_R[h_i](s,x_i+s v,v)dv ds.        (BFD11)

There is no exit replacement in this calculation: all straight flights stay in the fixed actual source region, and the actual terminal values are retained or discarded with their nonnegative sign. In particular, only the negative fan cost is an unpaid input; the positive fan cost is a consequence of it and the initial mean.

## 4. From one fan to a common receiving cylinder

Let E=(T_0,T) x B_J, and for (t,x) in E put

    v_i(t,x)=(x-x_i)/t.

BFD1 ensures |v_i|<V. For every u in B_r, |u-v_i|<R. The receiving value reflected about v_i is nonnegative, so

    h_i(t,x,u)
       <=(delta_(u-v_i)^2 h_i(t,x,v_i))_+
                                      +2h_i(t,x,v_i).

After integrating u and using |u-v_i|^(d+sigma)<=R^(d+sigma),

    int_(B_r) h_i(t,x,u)du
      <=R^(d+sigma)P_R[h_i](t,x,v_i)
                             +2|B_r|h_i(t,x,v_i).     (BFD12)

For each fixed t, the change of variables x=x_i+t v has Jacobian t^d. Therefore

    int_E P_R[h_i](t,x,v_i(t,x)) dx dt <=T^d M_i^+,
    int_E h_i(t,x,v_i(t,x)) dx dt
                         <=T^d Delta sup_t H_i(t).   (BFD13)

Combining BFD9--13 gives the ORIGINAL receiving-mass estimate

    int_E int_(B_r) h_i(t,x,u)du dx dt <= C_F A_i,

    C_F=2T^d exp(beta_R T)
                     [R^(d+sigma)/lambda+|B_r|Delta]. (BFD14)

All factors are retained. In particular the geometry needed to reach a common spatial set is encoded in V>(J+M)/T_0, and the receiving radius must exceed V+r. This is not a short-time estimate with constants independent of the travel geometry.

## 5. Complementarity forces a diverging negative fan cost

Suppose the two ORIGINAL profiles also obey

    h_0(t,x,u)+h_1(t,x,u)>=alpha^(-1)                 (BFD15)

on E x B_r. The native identity h_0+h_1=alpha^(-1)+2KQ with Q>=0 has this property. Integrating BFD15 and applying BFD14 proves

    (Delta |B_J| |B_r|)/(C_F alpha)
       <=H_0^0+H_1^0+2S T |B_V|
                             +(Lambda/2)(M_0^-+M_1^-). (BFD16)

Equivalently,

    M_0^-+M_1^-
       >= [2Delta |B_J| |B_r|/(Lambda C_F)]alpha^(-1)
          -(2/Lambda)[H_0^0+H_1^0+2S T |B_V|].       (BFD17)

Thus bounded source, bounded initial receiving masses and fixed common geometry force an off-contact negative-curvature debit of order alpha^(-1). A uniform bound on M_0^-+M_1^- would give a completed finite-locus contradiction in this additional class. No endpoint-map regularity, common probability law, smooth minimizer graph, convex velocity profile or center control is used.

BFD17 is a necessary condition, not a bound on the actual native fan cost. In particular it does not contradict the already established finite receiving-curvature budget along actual selected trajectories: BFD4 uses a different measure, and there is no proved domination between them.

## 6. Native initialization and limit order

An actual initial minimum seed can provide BFD5. For example, if v_i^0 is a true minimum of h_i(0,x_i,.) with value m_i>=0, |v_i^0|<=M_min, and

    int_(|u-v_i^0|<=R_rec)
      [h_i(0,x_i,u)-m_i]|u-v_i^0|^(-d-sigma)du <=S_min,

then for R_rec>=V+M_min,

    H_i^0<=|B_V|m_i+(V+M_min)^(d+sigma)S_min.          (BFD18)

This is the actual receiving-fiber seed, not a spatially averaged surrogate or a value evaluated at a future receiver.

For a native sequence, fix T_0,T,J,V,r,R and the required spatial/classical receiving margins first; then take a classical index large enough to contain them. Apply BFD7 by the finite-radius essential passage at that index. Perform the deterministic integrations before the native limit. The initial means and source cap must be uniform at that stage. No R to infinity limit is needed. Finally, if the native geometry and constants permit alpha to decrease, BFD17 forces the displayed debit or rules out a uniformly bounded-debit family.

## 7. Provenance and precise next obligation

- The essential finite-radius source convention is consistent with the inherited NSE construction, `../../2026-11-04-window/core_native_brownian_center_envelope_law.md`, blob `15ac751466206b6d6582058b09d1e3eaa28de537`. BFD7 is proved directly here and does not require the source point to be a contact.
- The averaged minimum seed is the all-dimensional finite-radius calculation underlying CEC, `scalar_actual_center_controls_and_variation.md`, blob `197fb773018e70af70517f0f6131c9dc064deea5`.
- AFC, `paired_source_affine_tilt_finite_height_coverage.md`, blob `448f81212a4e3f201162317d8f4ff76edb663301`, has a full off-contact curvature assumption that pays this cost, but gives stronger pointwise coverage by using its affine structure and both source signs.
- BFD is not QBT's actual-to-ballistic own-envelope estimate: it imposes no semiconcavity on an auxiliary observable and makes no small-age actual-law substitution. It is also not a Gibbs fan identity; its debit is the finite-radius negative second difference of the original profile.

NEXT EXECUTABLE OBLIGATION: control BFD4's negative curvature on the same original straight receiver fan from the native paired source, or exhibit a source-compatible mechanism that forces its divergence while preserving both native initial seeds. A budget from another law or an off-contact collision-row commutation does not provide that control.

No historical source or shared navigation file was modified.
