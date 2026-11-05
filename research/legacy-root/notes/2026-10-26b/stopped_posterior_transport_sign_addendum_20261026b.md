# Transport-sign correction for the stopped posterior PDE application

Date: 2026-10-26. Author: `/root/alternative_analysis`.
Status: explicit correction and application review of a seam found by `/root`.
The earlier frozen source is preserved upstream in milestone M5, commit
`e8034d9ed382caf84cb3cd8d6900f522b9baf04d`; the old audit files are retained.
The parent has corrected the working SPE source. The earlier reviews,
including the author's, did not catch the sign mismatch.

Affected source: `stopped_record_posterior_energy_20261026b.md` (SPE),
Git `42e8cdb0b4034dbeb510aa53923073a3a79aae5b`.
Related forward-coordinate inputs: OPE Git
`310aad6a29a8bbc1419fa1e9404291ff31287a80` and KPF Git
`ac1276d10faea5a79182ebfb2f8aa728c9651f07`.

## TSA1. The exact mismatch

The authoritative equation has physical transport

    f_t+v dot grad_x f=L_K f+h.

Its backward evaluation f(t_*-r,X_r,V_r) uses X'=-V. SPE instead
declares Y'=+V and then writes f(t_*-r,Y_r,V_r), without reflecting
the spatial argument. With that literal unreflected reading its drift
contains the extra term 2v dot grad_x f. Thus SPE1's sentence invoking
the original Dynkin argument was not correct as written.

SPE's posterior theorem conditional on the displayed small-deficit
hypothesis (SPE1.1) is unaffected: it is a Markov-information statement
and its proof never uses a differential equation for the posterior.
The original PDE application needs the following explicit coordinate map.

## TSA2. Corrected forward-coordinate reading

Keep every forward-coordinate proof in SPE, OPE and KPF literally, but
write the physical spatial coordinate as X=-Y and define

    g(t,y,v)=f(t,-y,v),
    h_tilde(t,y,v)=h(t,-y,v),
    K_tilde(t,y,v,w)=K(t,-y,v,w).

The reflected equation is

    g_t-v dot grad_y g=L_(K_tilde)g+h_tilde.

At process time r use the SCI coefficient formed from
K_tilde(t_*-r,y,v,w), and use Y'=+V. The backward evaluation now has
the correct drift:

    (-partial_t+v dot grad_y+L_(K_tilde))g
       =-h_tilde,

plus the same SCI consistency error when its approximating kernel is
used. Consequently every occurrence of the PDE predictor f in SPE1
must be read as g in these forward coordinates. In particular its
small-deficit hypothesis supplied by the original equation is

    E|I-g(t_*-(r wedge rho),Y_(r wedge rho),V_(r wedge rho))|
       =E|I-f(t_*-(r wedge rho),X_(r wedge rho),V_(r wedge rho))|
       <=delta.

The initial atoms are y_i=-x_i. Distinctness is preserved. The velocity
exit time is unchanged, and the absorbing pre/post spatial coordinates
are reflected bijectively. The actual velocity overshoot, canonical jump
mark, time, and nonjump-exit marker are unchanged. The deterministic
predictor on each exit record is therefore exactly the physical original
solution value, with no added exit-probability error.

Stable comparison, increment evenness, source bounds and the consistency
error are preserved. The positive-density and receiving-version arguments
remain precisely the forward-coordinate statements already proved. Their
spatial balls reflect to the same-radius physical balls, and all spatial
integrals and interior energy budgets are invariant under the unit-Jacobian
map y=-x. No new process, limiting argument or regularity assumption is
needed.

## TSA3. Equivalent direct backward-coordinate correction

One may instead work directly with the physical coordinate, replace SPE's
Y'=V by Y'=-V, and retain f rather than g. Its two-jump steering velocity
then becomes

    w=(y_i-y-a v_i-(r-b)v)/(b-a),

instead of the forward formula in SPE2. The endpoint affine determinant
has the same absolute magnitude (b-a)^d; the support balls, positivity,
short-time L1 continuity and receiving absolute continuity are unchanged.
KPF and OPE can be imported by the spatial reflection just described.

These are two equivalent conventions. They must not be mixed. This
addendum adopts TSA2 when citing the forward-coordinate files. With that
explicit correction, SPE's source deficit, constant-one interior posterior
energy, and no-exit-floor application are restored.

## TSA4. Review of the corrected source

The corrected SPE source at Git
`03f50b45ce5de6a6be074350a89886d2a6ce2d36` was read through its complete
application and compared with the previously read full source. It now
explicitly introduces Y=-X, uses g at every live and exit predictor, and
identifies the previous frozen version and its mistake.

For unambiguous operator bookkeeping write

    Ktilde0(t,y,v,w)=K(t,-y,v,w),
    Ktilde_epsilon(r,y,v,w)=K_epsilon(t_*-r,-y,v,w).

The first is the original reflected kernel in the equation for g; the
second is the SCI process kernel. At t=t_*-r the exact generator identity is

    -g_t+v dot grad_y g+L_(Ktilde_epsilon)g
       =-h(t,-y,v)+(L_(Ktilde_epsilon)-L_(Ktilde0))g.

This is the claimed original source plus the original SCI consistency
error, with no unbounded transport derivative remaining. Reflection does
not change any velocity derivative used in estimating that error.
It also preserves the sup norms of f and h, velocity ellipticity and
evenness, local spatial distances and margins, the whole spatial path
before stopping, and the original actual exit value. The record map is
bijective and independent of I, so posterior conditional expectations,
information loss, and the live receiving energy have exactly the same
values in the two coordinates. Complete positive velocity fibers map to
complete positive velocity fibers. The two-jump forward affine map and
its determinant in the unchanged SPE2 proof therefore remain valid.

Verdict: **NO_GAP_FOUND in the corrected PDE-application seam**, with the
original and approximating reflected kernels distinguished as above.
This is a targeted correction review, not a new audit of the unchanged
probability proof, and it does not erase the prior reviews' missed seam.
No stronger conclusion or resolution of the original target is asserted.
