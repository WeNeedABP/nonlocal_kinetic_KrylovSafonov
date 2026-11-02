# A two-mark density component needs an upper Lipschitz bound, not a lower slope

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: written elementary proper-class theorem; self-checked,
independent review requested. The original arbitrary-row target remains open.

## LTC1. Statement and relation to the saved MVT result

Let L be a scalar symmetric stable Levy process with measure
nu(dw)=c_sigma |w|^(-1-sigma)dw, 0<sigma<2. Consider

    V_t=v+L_t,
    X_t=x+integral_0^t g(s,X_s,V_s)ds.

Assume g is measurable in s and globally Lipschitz in (x,v), with

    |g(s,x,v)-v|<=r,
    |g(s,x,v)-g(s,y,w)|<=K_x|x-y|+K_v|v-w|.                 (LTC1.1)

Caratheodory solutions then exist uniquely for each cadlag velocity
path. For fixed T>0, a compact starting-phase set S and a compact
target rectangle Q of positive area, there is c_Q>0, depending only
on T,S,Q,c_sigma,sigma,r,K_x,K_v, such that

    Law_(x,v)(X_T,V_T)>=c_Q 1_Q(y,z)dy dz,   (x,v) in S.    (LTC1.2)

No monotonicity or positive lower velocity derivative is assumed.
The autonomous velocity-only theorem MVT is therefore valid under
weaker hypotheses than its original diffeomorphism proof uses.
This is still only a positive density component. A spatial atom may
coexist with (LTC1.2), including SFA's smooth flat-band example.

## LTC2. Independent finite-mark channel

For R>0 extract the finite measure

    j_R(w)=(c_sigma/2)R^(-1-sigma) 1_(|w|<=R),
    lambda_R=c_sigma R^(-sigma).

It is dominated by nu. Split L into an independent compound-Poisson
channel with this measure and a symmetric residual Levy process with
measure nu-j_R. Both the large-mark count and the truncated second
moment of the residual are bounded by those of nu. Splitting at M/2
and applying the L2 martingale maximal inequality yields

    P(sup_(s<=T)|L_s^res|>M)<=C_sigma c_sigma T M^(-sigma),

uniformly in R. Fix M large enough that the complementary event G
has probability at least 1/2. For bounded starting v, on G the path
B_s=v+L_s^res is bounded by a fixed M_0. Choose disjoint time bands
I_1=[T/4,T/3] and I_2=[2T/3,3T/4]. The event of exactly one channel
jump in each band and no other channel jump before T has probability

    p_R=exp(-lambda_R T)lambda_R^2 |I_1||I_2|>0.            (LTC2.1)

Conditioned on this event the two times lie in their bands, and the
marks z_1,z_2 are independent uniform variables on [-R,R], independent
of B. In particular this is an ACTUAL independent channel, not the
unsupported conditioning of a source-dependent residual future.

## LTC3. Fixed-final-velocity spatial map

Fix a path B in G and times t_i in I_i. For target final velocity z,
write w=z-B_T. Under the linear mark change

    z_2=w-z_1,

the velocity path equals B_s before t_1, B_s+z_1 between the two
jumps, and B_s+w after t_2. Let H_z(z_1) denote the resulting X_T.
Writing g=v+b with |b|<=r gives the exact estimate

    |H_z(z_1)-C_z-A z_1|<=rT,
    A=t_2-t_1>=T/3,
    C_z=x+integral_0^T B_s ds+(T-t_2)w.                    (LTC3.1)

For starting phases in S and target velocities in Q, both |w| and
|C_z| have fixed uniform bounds W,C_0 on G. Pick S_0>0 such that

    (T/3)S_0>C_0+sup_(y,z in Q)|y|+rT+1,

and then choose R>S_0+W. This order is noncircular: M was selected
from a bound uniform in R. Formula (LTC3.1) shows that
H_z([-S_0,S_0]) contains the whole spatial target interval for every
admitted z, path and pair of times. No one-to-one property is needed.

For two first marks a,a', with the same final-velocity target z,
the associated velocity paths differ only on [t_1,t_2), by a-a'.
The Lipschitz ODE estimate and Gronwall give

    |H_z(a)-H_z(a')|
      <=K_v A exp(K_x T)|a-a'|
      <=L_T |a-a'|,
    L_T=K_v T exp(K_x T).                                 (LTC3.2)

Thus the map is continuous, uniformly Lipschitz, and covers the
target interval. It may have flat segments and folds.

## LTC4. Elementary measure distortion replaces inverse derivatives

If H:I->R is L-Lipschitz and H(I) contains an interval J, then for
every Borel E subset J,

    |H^(-1)(E) intersect I|>=|E|/L.                        (LTC4.1)

Indeed Lipschitz maps enlarge one-dimensional outer Lebesgue measure
by at most L, as follows by covering a set by intervals and mapping
those intervals to intervals of at most L times their lengths.
Apply this to the Borel set A=H^(-1)(E) intersect I, whose image
contains E. Outer measure already gives the needed inequality;
there is no need to pull arbitrary completed null subsets back through
a map that may have flat pieces.

Apply this to H_z on [-S_0,S_0]. For any Borel target set E subset Q,
the mark transform (z_1,z_2)->(z_1,z=B_T+z_1+z_2) has Jacobian one.
All marks selected by |z_1|<=S_0 and z in the target interval lie
inside [-R,R]^2 because R>S_0+W. Fubini and (LTC4.1) give

    P((X_T,V_T) in E | B,t_1,t_2,channel event)
       >=(1/(4R^2)) integral |H_z^(-1)(E_z) intersect [-S_0,S_0]| dz
       >=|E|/(4R^2 L_T).                                  (LTC4.2)

Average over the event G and the channel event. They are independent,
so (LTC1.2) holds with

    c_Q=p_R/(8R^2 L_T)>0.                                 (LTC4.3)

The proof uses an upper Lipschitz constant to control measure
distortion. It never divides by a pointwise derivative, assumes a
nonzero Jacobian, or asserts full absolute continuity.

## LTC5. Exact significance and limitations

1. The earlier MVT lower-slope assumption is sufficient but not needed
   for its positive-component conclusion. Its final warning about a
   flat map should be read as a limitation of the diffeomorphism proof,
   not a counterexample to all minorization in the flat class.

2. A positive component at a FIXED macroscopic scale is consistent
   with SFA's atom and lack of a positive spatial Holder gain. For
   example, stable paths staying in a flat band retain the initial
   spatial value, while the two larger injected marks create the
   diffuse component. There is no assertion of a scale-invariant
   contraction for arbitrary rescaled altered transports.

3. The constant grows worse with K_x and K_v through L_T and the
   other fixed data. A solution-dependent classical Lipschitz bound
   for the QLE transport does not give a structural bound in this
   theorem. The paid no-compression lemma alone does not bound these
   upper Lipschitz constants.

4. Most decisively, the constant Levy center makes the residual future
   B independent of both injected marks. General source-dependent
   stable rows do not have that property after extracting a floor.
   Their residual dynamics can depend on the marked history. Thus
   this theorem is not a proof of the original arbitrary-row estimate.

The new useful implication is that a direct approach seeking only a
positive component need not demand a structural lower derivative of
an autonomous/fixed-environment transport. Upper distortion control
and affine covering suffice. Any extension must preserve the actual
conditional law and obtain uniform distortion, not rename dependent
future trajectories as frozen backgrounds.
