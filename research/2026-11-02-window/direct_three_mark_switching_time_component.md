# A switching-time channel gives a density component for measurable velocity transport

Date: 2026-11-02. Author: `/root/direct_contact`.
Status: written proof, self-checked; independent review requested.
This is a proper-class result with a constant stable velocity process.

## STC1. Statement

Let L be the scalar symmetric stable Levy process with measure
nu(dw)=c_sigma |w|^(-1-sigma)dw, 0<sigma<2, and let

    V_t=v+L_t,
    X_t=x+integral_0^t g(s,V_s)ds.

The deterministic function g is only assumed Borel measurable, with

    |g(t,v)-v|<=r                                               (STC1.1)

for every (t,v). Fix T>0, a compact starting-phase set S and a compact
target rectangle Q of positive area. There is a structural c_Q>0,
depending only on T,S,Q,c_sigma,sigma,r, such that

    Law_(x,v)(X_T,V_T)>=c_Q 1_Q(y,z)dy dz,   (x,v) in S.         (STC1.2)

This removes the upper and lower velocity derivative assumptions of
the saved MVT theorem, and the velocity Lipschitz assumption of LTC,
when the transport is independent of physical position. It does not
assert full absolute continuity or a Holder estimate for altered
transport. A flat transport band and its spatial atom remain allowed.

## STC2. A residual path bound independent of channel radius

Extract from nu the finite density

    j_Q0(w)=a_Q0 1_(|w|<=Q0),
    a_Q0=(c_sigma/2) Q0^(-1-sigma),
    lambda_Q0=2Q0 a_Q0=c_sigma Q0^(-sigma).

Here Q0 is a mark cutoff, distinct from the target rectangle Q.
The residual Levy measure nu-j_Q0 is symmetric and is bounded above
by nu. Splitting at M/2 and using the L2 maximal inequality gives

    P(sup_(s<=T)|L_s^res|>M)<=C_sigma c_sigma T M^(-sigma),

uniformly in Q0. Choose M so that the event G on which this supremum
is at most M has probability at least 1/2. Then
B_s=v+L_s^res is uniformly bounded by M_0 on G for all initial v
in S. This choice is made before Q0 and causes no circularity.

The extracted compound-Poisson channel is independent of B. We use
configurations with exactly three channel jumps, one in each band

    I_1=[T/8,T/6],     I_2=[T/3,2T/3],
    I_3=[5T/6,7T/8],

and no other channel jump before T. Their unnormalized joint density
in ordered times and marks is

    exp(-lambda_Q0 T) a_Q0^3 dt_1 dt_2 dt_3 dz_1 dz_2 dz_3.     (STC2.1)

All comparisons below use this actual independent finite-mark channel.

## STC3. Fixing the final velocity and reserving the switching time

For a target final velocity z, set w=z-B_T and choose

    z_1 in [-R-1,-R+1],
    z_2 in [2R-1,2R+1],
    z_3=w-z_1-z_2.                                           (STC3.1)

The velocity offsets on the four successive intervals are
0,z_1,z_1+z_2,w. For fixed B,t_1,t_3,z_1,z_2,z, let H_z(t_2) be the
resulting endpoint X_T. It has the exact formula

    H_z(t_2)=x+integral_0^(t_1) g(s,B_s)ds
       +integral_(t_1)^(t_2) g(s,B_s+z_1)ds
       +integral_(t_2)^(t_3) g(s,B_s+z_1+z_2)ds
       +integral_(t_3)^T g(s,B_s+w)ds.                        (STC3.2)

The coefficient field is kept fixed while differentiating the middle
jump time. Since it has no x dependence, changing that time only
changes which of the two displayed velocity offsets is used.
Consequently H_z is absolutely continuous and, almost everywhere,

    H_z'(t_2)=g(t_2,B_(t_2)+z_1)
                      -g(t_2,B_(t_2)+z_1+z_2),
    -z_2-2r<=H_z'<=-z_2+2r.                                 (STC3.3)

Choose R>r+2. Then H_z is strictly decreasing, with derivative bounded
away from zero and with uniform absolute Lipschitz constant

    L_R=2R+1+2r.                                             (STC3.4)

No derivative or continuity of g has entered.

## STC4. Uniform coverage of the target interval

Write g(s,q)=q+b(s,q), |b|<=r. Formula (STC3.2) yields

    H_z(t_2)=C_z+z_1(t_3-t_1)+z_2(t_3-t_2)+E(t_2),
    C_z=x+integral_0^T B_s ds+w(T-t_3),
    |E(t_2)|<=rT.                                          (STC4.1)

On G, starting points and target velocities range over compact sets,
so |w|<=W and |C_z|<=C_0 for fixed constants W,C_0. Replacing z_1,z_2
by -R,2R introduces an additional error at most 2T. The leading term
is R(t_1+t_3-2t_2). At the two endpoints of I_2,

    t_1+t_3-2(T/3)>=7T/24,
    t_1+t_3-2(2T/3)<=-7T/24.                                (STC4.2)

Thus choose R still larger, if necessary, so that

    (7T/24)R>C_0+sup_(y,z in Q)|y|+(r+2)T+1.                (STC4.3)

Every H_z then maps I_2 onto an interval containing the entire spatial
target interval, uniformly over all good residual paths and all other
parameters under consideration. Finally choose

    Q0>max(2R+1,W+R+2).

All three marks in (STC3.1) lie strictly inside the extracted channel.
Again M and the probability of G were fixed independently of Q0.

## STC5. Integrating the actual channel law

For any Borel set A in the spatial target interval, Lipschitz measure
distortion and coverage give

    |{t_2 in I_2:H_z(t_2) in A}|>=|A|/L_R.                 (STC5.1)

This also follows from the one-dimensional monotone change of
variables; only the upper absolute derivative is needed for the lower
density. Under z_3=z-B_T-z_1-z_2, the mark-volume element is
dz_1 dz_2 dz. For a Borel phase set E subset Q, integrate (STC2.1)
first over t_2 and then over z. Equation (STC5.1) gives a factor
|E|/L_R. The z_1 and z_2 intervals each have length two. Integrating
over t_1 in I_1 and t_3 in I_3 and averaging over G, whose probability
is at least one half, proves (STC1.2) with

    c_Q=2 exp(-lambda_Q0 T) a_Q0^3 |I_1||I_3|/L_R>0.        (STC5.2)

Every selected object is fixed by the displayed structural data.
The proof has no undefined inverse-Jacobian expectation and no
unproved assumption that the full endpoint law has a density.

## STC6. Time-integrated complementary receiving sources

The constants can be chosen uniformly when T ranges over a compact
positive interval [T_a,T_b], with T_a>0: use the worst residual bound,
the lower band separation T_a, and the upper size T_b. The same
argument, also after a deterministic time shift, therefore gives

    integral_(T_a)^(T_b) E A(t,X_t,V_t)dt
       >=c integral_(T_a)^(T_b) integral_Q A(t,y,z)dy dz dt     (STC6.1)

for every nonnegative Borel A and fixed common compact Q, uniformly
over the class (STC1.1) and the fixed starting compact set. This is
a genuine running-source lower bound for this proper class.

In particular two such processes, even with different deterministic
velocity-only transports g_0,g_1 satisfying the same bound, cannot
both have arbitrarily small expected complementary costs A_0,A_1
if A_0+A_1 is bounded below on the same time-phase rectangle.
This assertion concerns expectations under the actual processes;
it is not an infimum over arbitrary spatial/history-dependent controls.

## STC7. Why this does not close the original contact route

- The residual path must be independent of the selected channel marks
  and times. For arbitrary state-dependent rows, a selected jump
  changes the future residual dynamics, so (STC3.2) is not the actual
  conditional endpoint formula. The lower stable floor alone does
  not supply this independence.
- For spatially dependent g, varying t_2 changes X on subsequent
  intervals and therefore changes their transport values. The direct
  derivative (STC3.3) is then false. LTC treats a globally Lipschitz
  spatial field with a corresponding structural upper distortion
  cost; no such cost is available for a general QLE field.
- Macroscopic minorization does not imply scale-invariant smoothing
  for all altered transports. A fixed flat band may retain an atom,
  even though larger excursions create the component proved here.
- On a local equation region, a stopped version additionally needs
  the selected paths and marks to stay in that region. This is not
  silently supplied by a whole-space channel construction.

The positive methodological conclusion is precise: for a fixed
constant stable center and velocity-only bounded transport error,
switching time supplies quantitative spatial randomness even when
the velocity derivative degenerates completely. The remaining direct
research must control the true spatial/history response or preserve
the original kinetic relation; no lower-slope assumption is necessary
merely for this proper-class density component.
