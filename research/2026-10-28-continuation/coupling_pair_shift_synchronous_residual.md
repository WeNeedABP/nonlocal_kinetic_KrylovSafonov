# Exact pair shift coupling with only the unmatched residual

Date: 2026-10-28. Author: /root/ihl_audit.
Status: exact frozen-row/predictable-generator construction in d=1.
It supplies no homogeneous Lyapunov barrier or complete coupling theorem.

Fix 0<sigma<2 and two current increment-even rows k_1,k_2 satisfying
lambda |w|^{-1-sigma}<=k_i(w)<=Lambda |w|^{-1-sigma}. The rows may be
predictably selected from the current pair state. Write

    ell(w)=|w|^{-1-sigma},  W=V_1-V_2,  d=W-u!=0,

where u is a predictable desired difference after a selected jump.
Put

    j_d^+(w)=(lambda/2) min(ell(w),ell(w+d)).

Use a joint channel with jumps (Delta V_1,Delta V_2)=(w,w+d)
and intensity j_d^+(w)dw, and its reflected joint channel
(-w,-w-d) with the same parameter intensity. Both channels have
finite rate. Their combined marginal density, for EITHER velocity, is

    j_d(w)=(lambda/2)[min(ell(w),ell(w+d))
                              +min(ell(w),ell(w-d))].       (PCS1)

It is even and satisfies j_d<=lambda ell. Thus the two selected
marginal kernels are identical, despite the two original rows being
different.

Now couple synchronously all remaining common jumps, using density

    min(k_1(w),k_2(w))-j_d(w)>=0

and joint increment (w,w). Finally give the first velocity its excess
k_1-min(k_1,k_2) alone, and the second its excess
k_2-min(k_1,k_2) alone. Adding these contributions gives exactly k_i
for each marginal. The two selected channels together are symmetric;
the synchronous and excess components are each symmetric as joint
measures. Hence no truncation drift is
introduced, for any 0<sigma<2.

The synchronous jumps do not change W. The unmatched residual has
the exact even difference density

    k_res(w)=|k_1(w)-k_2(w)|
                  <=(Lambda-lambda)|w|^{-1-sigma}.          (PCS2)

This improves the cruder 2Lambda bound obtained by evolving all
unselected jumps independently. In particular there is no residual
difference noise when the two rows coincide.

The first selected channel makes W'=u, and the reflected one makes
W'=2W-u. A direct split at w=-d/2 gives

    integral min(ell(w),ell(w+d))dw
                    =2^{1+sigma}/(sigma |d|^sigma).

Thus each atom has rate lambda 2^sigma/(sigma |W-u|^sigma).
For an admissible generator test phi of W, for example phi in C_c^2,
the exact difference generator is

    I_res phi(W)
      + [lambda 2^sigma/(sigma |W-u|^sigma)]
                         [phi(u)+phi(2W-u)-2phi(W)].        (PCS3)

Writing q_phi(W,w)=[phi(W+w)+phi(W-w)-2phi(W)]/2 gives the safe
upper bound

    I_res phi(W) <= (Lambda-lambda)
                       integral (q_phi(W,w))_+ ell(w)dw.   (PCS4)

This is an upper bound, not a claim that every bounded residual
density is attained independently of the selected control.

## Homogeneous ratio equation and its unresolved obligation

For Y=X_1-X_2>0, let 0<alpha<sigma, beta=1/(1+sigma),
a=alpha/(1+sigma), and

    F(Y,W)=Y^a phi(W/Y^beta),   z=W/Y^beta.

The kinetic drift and collision terms have the common scale
Y^{(alpha-sigma)/(1+sigma)}. After selecting the target difference
u_phys=Y^beta u, their safe upper bound is that scale times

    z[alpha phi(z)-z phi'(z)]/(1+sigma)
    +(Lambda-lambda) integral (q_phi(z,w))_+ |w|^{-1-sigma}dw
    +(lambda 2^sigma/sigma)
          [phi(u)+phi(2z-u)-2phi(z)]/|z-u|^sigma.            (PCS5)

A positive C2 profile with matching centered power tails and strictly
negative controlled right side would be a substantive new result.
No such profile is proved here. At a global profile minimum, both
jump contributions are nonnegative, so its location must have z<0
if kinetic transport is to pay them. A simply translated power
|z+R|^alpha has the right minimum location but fails in the far
incoming tail: its transport contribution is positive of order
alpha R |z|^alpha, while its nonlocal terms have order
|z|^{alpha-sigma}. It cannot be used without a different tail design.

The construction above is an exact generator coupling. A process-level
use near W=u, where the selected rate diverges, must still be obtained
by stopping/truncation and a paid limit or another existence argument.
Neither that limit nor a Lyapunov inequality is asserted by this note.
